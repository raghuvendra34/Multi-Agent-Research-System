# Multi-Agent Research System

An autonomous AI-powered research pipeline that performs web research, extracts relevant information, generates structured reports, and evaluates its own output through a multi-agent workflow.

## Demo

**Live Application:** https://multi-agent-research-system-cofqqslrvdsoqprsmugb7n.streamlit.app/

**Video Walkthrough:** https://drive.google.com/drive/folders/1tqySos9rIAww6SuiuM2hV6D8UO-9ypQQ?usp=drive_link

## Overview

The Multi-Agent Research System automates the research process using a sequence of specialized AI agents. Given a research topic, the system searches for relevant sources, extracts information, generates a comprehensive report, and performs a quality review before presenting the final output.

The workflow is designed to demonstrate agent-based AI systems, automated research pipelines, large language model orchestration, and tool integration.

---

## Features

* Automated web research
* Multi-agent architecture with independently specialized agents
* Intelligent content extraction and processing
* Structured report generation
* Automated report evaluation and feedback
* Interactive Streamlit interface
* LLM-agnostic backend powered by OpenRouter, currently running Meta Llama 3.3 70B Instruct

---

## System Architecture

```text
Search Agent → Reader Agent → Writer Chain → Critic Chain
```

### Search Agent

Searches the web for relevant and reliable information related to the user's topic.

### Reader Agent

Analyzes search results and extracts content from the most relevant sources.

### Writer Chain

Synthesizes collected information into a well-structured research report.

### Critic Chain

Evaluates the generated report, assigns a quality rating, and provides improvement suggestions.

---

## Technology Stack

* Python 3.11+
* LangChain
* LangGraph
* OpenRouter (Meta Llama 3.3 70B Instruct)
* Streamlit
* Tavily Search API
* BeautifulSoup4
* Pandas

---

## LLM Configuration

The system accesses its language model through OpenRouter's OpenAI-compatible API, using LangChain's `ChatOpenAI` client pointed at OpenRouter's endpoint:

```python
llm = ChatOpenAI(
    model="meta-llama/llama-3.3-70b-instruct",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0,
)
```

Temperature is set to `0` to keep outputs deterministic and factual, which suits research report generation. Because OpenRouter exposes a single OpenAI-compatible interface across many model providers, the underlying model can be swapped by changing the `model` parameter alone, with no changes to agent logic.

---

## Project Structure

```text
Multi-Agent-Research-System/
│
├── agents.py
├── tools.py
├── pipeline.py
├── app.py
├── requirements.txt
├── .gitignore
└── .env
```

### File Description

| File               | Description                                                        |
| ------------------ | ------------------------------------------------------------------ |
| `agents.py`        | Defines Search Agent, Reader Agent, Writer Chain, and Critic Chain |
| `tools.py`         | Web search and content extraction tools                            |
| `pipeline.py`      | Orchestrates the complete research workflow                        |
| `app.py`           | Streamlit user interface                                           |
| `requirements.txt` | Project dependencies                                               |

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/raghuvendra34/Multi-Agent-Research-System.git
cd Multi-Agent-Research-System
```

### Create a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### Run the Application

```bash
streamlit run app.py
```

---

## Workflow

```text
User Query
     │
     ▼
Search Agent
     │
     ▼
Reader Agent
     │
     ▼
Writer Chain
     │
     ▼
Critic Chain
     │
     ▼
Final Research Report
```

---

## Deployment

The application can be deployed on Streamlit Community Cloud.

### Steps

1. Push the repository to GitHub.
2. Create a new application on Streamlit Community Cloud.
3. Select `app.py` as the entry point.
4. Add the following secrets:

```toml
OPENROUTER_API_KEY = "your_openrouter_api_key"
TAVILY_API_KEY = "your_tavily_api_key"
```

5. Deploy the application.

---

## Future Improvements

* Multi-source report synthesis
* Research report export (PDF/DOCX)
* Citation and reference generation
* Memory-enabled agents
* Model comparison across additional OpenRouter-hosted LLMs
* Advanced source ranking and verification

---

## LangGraph pipeline (`graph_pipeline.py`)

The original `pipeline.py` runs Search -> Reader -> Writer -> Critic in a fixed sequence, and the Critic's feedback is printed and discarded. `graph_pipeline.py` expresses the same four stages as a LangGraph `StateGraph` with shared state (`ResearchState`) and closes the review loop:

- Nodes: `search`, `reader`, `writer`, `critic` (agents/chains reused from `agents.py`)
- A conditional edge after `critic` parses the `Rating: X/10` score: rating >= 7.0 ends the run; otherwise the report loops back to `writer` with the critic's feedback appended to its input
- The loop is bounded (`MAX_REVISIONS = 2`) so it always terminates

Run it the same way: `python graph_pipeline.py`

---

## Author

Raghuvendra Kumar

GitHub: https://github.com/raghuvendra34