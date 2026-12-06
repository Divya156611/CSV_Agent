# 📊 CSV AI Agent

[![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Agents%20%26%20Tools-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Memory-0E7C7B?style=for-the-badge)](https://www.langchain.com/langgraph)
[![Groq](https://img.shields.io/badge/Groq-LLM%20Inference-F55036?style=for-the-badge)](https://groq.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?style=for-the-badge)](https://docs.astral.sh/uv/)

An interactive, conversational **Agentic AI Data Analyst** built with **Python**, **Streamlit**, **LangChain**, **LangGraph**, **Groq API**, and **Pandas**. Upload any CSV file and ask natural language questions to inspect schemas, filter rows, and compute aggregations without writing a single line of Pandas code.

---

## 📖 Project Overview

Exploring and summarizing raw CSV datasets typically requires writing repetitive Pandas scripts or spreadsheet formulas. **CSV AI Agent** bridges that gap by pairing a fast LLM hosted on **Groq** with custom **LangChain tools** backed by **Pandas** and **LangGraph** memory, all wrapped in an approachable **Streamlit** chat interface.

### Real-World Use Cases
- **Quick Exploratory Data Analysis (EDA):** Inspect dataset dimensions, column types, and sample records immediately after uploading a CSV.
- **Ad-Hoc Business Reporting:** Ask plain-English questions about sales, orders, categories, or regions and let the agent translate them into Pandas queries.
- **Interactive Follow-Up Analysis:** Retain conversational context across turns so users can ask follow-up questions without repeating earlier criteria.
- **Learning Agentic AI:** Serves as a clean, practical reference project demonstrating LLM tool calling, Pandas integration, and stateful conversational workflows.

---

## ✨ Key Features

- **CSV Upload & Instant Preview:** Upload `.csv` files directly through the Streamlit interface, view the first 5 rows in an interactive table (`st.dataframe`), and see the loaded row count.
- **Natural Language Chat Interface:** Conversational UI built with Streamlit's `st.chat_input` and `st.chat_message`, maintaining visible chat history in `st.session_state.messages`.
- **Custom Pandas Tool Calling:** Equips the AI agent with three dedicated `@tool` functions (`get_data_info`, `filter_tool`, and `analyze_Data`) to inspect, filter, and compute statistics on the uploaded dataset.
- **Conversational Memory:** Uses LangGraph's `InMemorySaver` checkpointer (`thread_id="1"`) so the agent remembers prior questions and tool results within the session.
- **Fast Groq Inference:** Powered by `ChatGroq` (`openai/gpt-oss-20b`) configured at `temperature=0` for deterministic, analytical responses.
- **Environment-Based API Key Validation:** Loads `GROQ_API_KEY` from a local `.env` file via `python-dotenv` and stops gracefully with an error message if the key is missing.
- **Included Sample Dataset:** Ships with [`ecommerce_sales_dataset.csv`](ecommerce_sales_dataset.csv) (200 e-commerce order records) so you can test the agent right away.

---

## 🛠️ Technology Stack

| Technology | Package / Identifier | Role in the Project |
| :--- | :--- | :--- |
| **Python** | `>=3.14` | Core programming language |
| **Streamlit** | `streamlit` | Web UI, `.csv` file uploader, DataFrame preview, and chat interface |
| **LangChain** | `langchain` | Agent construction (`create_agent`) and custom `@tool` definitions |
| **LangChain Groq** | `langchain-groq` | `ChatGroq` integration connecting the agent to `openai/gpt-oss-20b` |
| **LangGraph** | `langgraph` | Stateful conversational memory via `InMemorySaver` |
| **Pandas** | `pandas` | CSV ingestion (`pd.read_csv`), schema inspection, `query()` filtering, and analytics |
| **Dotenv** | `dotenv` | Loads `GROQ_API_KEY` securely from `.env` |
| **uv** | `uv` | Virtual environment management and fast dependency installation |

---

## 🏗️ Project Architecture

When a user uploads a CSV file and submits a question, Streamlit stores the DataFrame in memory and passes the query to the LangGraph-backed LangChain agent. The Groq LLM decides which Pandas tool(s) to invoke, executes them against the active DataFrame, and returns a synthesized natural language answer.

```mermaid
flowchart TD
    A["User Uploads CSV File (Streamlit UI)"] --> B["pd.read_csv & set_df(df)"]
    B --> C["Preview First 5 Rows & Row Count"]
    C -.-> D["User Enters Question (st.chat_input)"]
    D --> E{"Is _df Loaded?"}
    E -- "No" --> F["Display Warning: Upload CSV First"]
    E -- "Yes" --> G["run_agent(query) with thread_id=1"]
    G --> H["LangChain Agent + LangGraph InMemorySaver"]
    H --> I["Groq LLM (ChatGroq: openai/gpt-oss-20b)"]
    I --> J{"Tool Selection"}
    J --> K["get_data_info: Shape, dtypes & head()"]
    J --> L["filter_tool: _df.query(condition)"]
    J --> M["analyze_Data: eval(expression) on df"]
    K --> I
    L --> I
    M --> I
    I --> N["Final Response Rendered in st.chat_message"]
```

---

## 📁 Project Folder Structure

```text
CSV-AGENT/
├── src/
│   └── csv_agent/
│       └── __init__.py              # Package initialization stub
├── .gitignore                       # Git ignore rules (__pycache__, .venv, build artifacts)
├── .python-version                  # Pinned Python version (3.14)
├── app.py                           # Main Streamlit app, LangChain tools, and LangGraph agent
├── ecommerce_sales_dataset.csv      # Sample dataset (200 e-commerce order rows)
├── pyproject.toml                   # Project metadata and build configuration (uv_build)
├── README.md                        # Project documentation
└── requirements.txt                 # Python dependencies
```

> **Note:** A local `.env` file (containing your `GROQ_API_KEY`) and `.venv/` virtual environment will also live in the root directory during local development. Keep `.env` out of version control.

---

## ⚙️ Installation and Setup

Follow these steps to set up the project locally using the **uv** package manager.

### Prerequisites
- [uv](https://docs.astral.sh/uv/getting-started/installation/) installed on your system
- Python **3.14+** (can be managed automatically by `uv` using `.python-version`)
- A **Groq API Key** (free developer tier available from [Groq Console](https://console.groq.com/))

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/CSV-AGENT.git
cd CSV-AGENT
```

### 2. Create a Virtual Environment with `uv`

```bash
uv venv --python 3.14
```

Activate the virtual environment:

- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies

Install the exact dependencies listed in `requirements.txt` using `uv`:

```bash
uv pip install -r requirements.txt
```

---

## 🔐 Environment Variables

This application requires a **Groq API key** to communicate with the `openai/gpt-oss-20b` model. Each user must generate their own key from the [Groq Console](https://console.groq.com/).

1. Create a `.env` file in the root directory of the project (`CSV-AGENT/.env`).
2. Add your Groq API key to the file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

`app.py` automatically resolves `.env` relative to its own directory using `pathlib.Path` and `load_dotenv(..., override=True)`. If `GROQ_API_KEY` is missing or empty, the Streamlit app displays an error and halts execution.

> **Security Tip:** Never commit your `.env` file or hardcode API keys into source files. Consider adding `.env` to `.gitignore` before pushing changes to GitHub.

---

## ▶️ How to Run the Application

With your virtual environment activated and `.env` configured, start the Streamlit server:

```bash
streamlit run app.py
```

Or run it directly through `uv` without manually activating the environment:

```bash
uv run streamlit run app.py
```

Once started, open the local URL printed in your terminal (typically `http://localhost:8501`), upload a `.csv` file (such as the included `ecommerce_sales_dataset.csv`), and start asking questions.

---

## 💬 Example Queries

Using the included [`ecommerce_sales_dataset.csv`](ecommerce_sales_dataset.csv) (which contains columns such as `order_id`, `order_date`, `customer_id`, `product`, `category`, `quantity`, `unit_price_inr`, `discount_percent`, `payment_method`, `region`, `order_status`, and `shipping_days`), try asking:

### Dataset Exploration (`get_data_info`)
- *"What columns and data types are in this dataset?"*
- *"How many rows and columns are in the uploaded CSV?"*

### Filtering Rows (`filter_tool`)
- *"Show all orders from the North region that were Cancelled."*
- *"Filter orders where `category == 'Electronics'` and `quantity >= 3`."*
- *"Find all Delivered orders with `shipping_days > 5`."*

### Aggregations & Statistics (`analyze_Data`)
- *"What is the average `unit_price_inr` by `category`?"*
- *"How many orders are there for each `order_status`?"*
- *"Which `payment_method` is used most frequently?"*
- *"Calculate the total quantity sold per `region`."*

### Conversational Follow-Ups (LangGraph Memory)
- *"Break that down by `region` as well."*
- *"Now filter only the Delivered ones from that category."*

---

## 🧠 How It Works

`app.py` connects five core components into a cohesive agentic workflow:

1. **Streamlit (Frontend & Session State):**
   - Renders the header (`📊 CSV AI Agent`) and a CSV-only file uploader (`st.file_uploader`).
   - Parses the uploaded file with `pd.read_csv(file)`, saves it via `set_df(df)`, displays the top 5 rows (`st.dataframe(df.head())`), and confirms the row count.
   - Manages chat rendering through `st.session_state.messages` and blocks queries with a warning if no CSV has been uploaded yet.

2. **Pandas (Data Engine):**
   - Stores the active dataset in `_df` and powers all data inspection (`_df.shape`, `_df.dtypes`, `_df.head()`), row filtering (`_df.query(condition)`), and expression evaluation (`eval(expression)` with `df = _df`).

3. **LangChain (Agent & Tools):**
   - Exposes three `@tool` functions to the model:
     - `get_data_info()` — Returns shape, column data types, and the first 5 rows.
     - `filter_tool(condition: str)` — Executes a Pandas `.query()` filter and returns matching rows.
     - `analyze_Data(expression: str)` — Evaluates a Pandas expression on `df` for aggregations and metrics.
   - Guides tool usage via a dedicated `system_prompt` instructing the agent to check `get_data_info` first whenever column names are uncertain.

4. **Groq API (`ChatGroq`):**
   - Runs `openai/gpt-oss-20b` with `temperature=0` to reason over user questions, choose the appropriate tool arguments, and format answers cleanly.

5. **LangGraph (`InMemorySaver`):**
   - Attached as the `checkpointer` in `create_agent(...)` and invoked with `{"configurable": {"thread_id": "1"}}`, preserving conversation state and prior tool outputs in memory across user turns.

---

## 🚀 Future Improvements

Realistic enhancements that can extend this project further:
- **Interactive Charts & Visualizations:** Add a plotting tool (using Plotly, Altair, or Matplotlib) so the agent can generate bar charts, line trends, and histograms directly in Streamlit.
- **Safer Expression Execution:** Replace `eval()` in `analyze_Data` with a restricted AST validator or sandboxed execution environment to harden against unsafe expressions.
- **Per-Session State Isolation:** Store the DataFrame and LangGraph `thread_id` inside `st.session_state` (instead of a module-level `_df` and fixed `thread_id="1"`) to cleanly support multiple concurrent users or resetting conversations when uploading a new CSV.
- **Multi-Format & Multi-File Support:** Extend ingestion to `.xlsx` spreadsheets or allow joining and comparing multiple uploaded CSV files.
- **Downloadable Results:** Add a `st.download_button` to export filtered tables returned by `filter_tool` as CSV files.
- **Sidebar Controls:** Allow users to switch Groq models, adjust temperature, or clear chat memory from a Streamlit sidebar.

---

## 👤 Author Information

**Divya Bisht**  
- GitHub: [https://github.com/your-username](https://github.com/your-username) *(replace `your-username` with your GitHub handle)*

---

*Built as a practical Agentic AI & Data Analytics project demonstrating LLM tool calling, Pandas data exploration, LangGraph memory, and conversational Streamlit interfaces.*
