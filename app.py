import pandas as pd
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()

if not GROQ_API_KEY:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()
# Global variable
_df: pd.DataFrame = None

def set_df(df: pd.DataFrame):
    global _df
    _df = df


if "messages" not in st.session_state:
    st.session_state.messages = []


@tool
def get_data_info():
    """Get columns, data types, and first 5 rows of uploaded CSV."""
    if _df is None:
        return "No CSV file uploaded."

    return f"""
        shape: {_df.shape}
        columns & types: {_df.dtypes.to_string()}
        first 5 rows:
        {_df.head().to_string()}
    """


@tool
def filter_tool(condition: str):
    """Filter rows using a pandas query condition."""
    if _df is None:
        return "No CSV file uploaded."

    try:
        result = _df.query(condition)
        return f"Found {len(result)} rows:\n{result.to_string()}"
    except Exception as e:
        return f"Error: {e}"


@tool
def analyze_Data(expression: str):
    """Run a pandas expression on the dataframe (df)."""
    if _df is None:
        return "No CSV file uploaded."

    try:
        df = _df
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


all_tools = [get_data_info, filter_tool, analyze_Data]

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY,
    temperature=0
)

system_prompt = """
You are a data analyst assistant. You help users explore and analyze CSV data.
Use the tools to answer questions:
  - get_data_info -> see columns, data types and sample rows
  - filter_tool -> filter rows by condition
  - analyze_Data -> run pandas expressions for stats and aggregations
Always use get_data_info first if you are unsure about the column names.
"""

memory = InMemorySaver()

agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt=system_prompt,
    checkpointer=memory
)


def run_agent(query: str):
    res = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        {"configurable": {"thread_id": "1"}}
    )
    answer = res["messages"][-1].content
    return answer


# Streamlit UI
st.header("📊 CSV AI Agent")

file = st.file_uploader(label="Select your CSV File", type="csv")

if file is not None:
    try:
        df = pd.read_csv(file)
        set_df(df)
        st.dataframe(df.head())
        st.success(f"Loaded {df.shape[0]} rows.")
    except Exception as e:
        set_df(None)
        st.error(f"Error reading CSV file: {e}")


for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])


query = st.chat_input("Ask anything.....")

if query:
    if _df is None:
        st.warning("Please upload a CSV file first.")
    else:
        st.chat_message("user").markdown(query)
        st.session_state.messages.append(
            {"role": "user", "content": query}
        )

        res = run_agent(query)

        st.chat_message("assistant").markdown(res)
        st.session_state.messages.append(
            {"role": "assistant", "content": res}
        )
