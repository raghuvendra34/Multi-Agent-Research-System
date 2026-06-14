# Multi-Agent Research System

An autonomous AI-powered research pipeline that performs web research, extracts relevant information, generates structured reports, and evaluates its own output through a multi-agent workflow.

## Live Demo

**Application:** https://multi-agent-research-system-cofqqslrvdsoqprsmugb7n.streamlit.app/

## Overview

The Multi-Agent Research System automates the research process using a sequence of specialized AI agents. Given a research topic, the system searches for relevant sources, extracts information, generates a comprehensive report, and performs a quality review before presenting the final output.

The workflow is designed to demonstrate agent-based AI systems, automated research pipelines, large language model orchestration, and tool integration.

---

## Features

* Automated web research
* Multi-agent architecture
* Intelligent content extraction and processing
* Structured report generation
* Automated report evaluation and feedback
* Interactive Streamlit interface
* Powered by Google's Gemini models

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
* Google Gemini 2.5 Flash
* Streamlit
* Tavily Search API
* BeautifulSoup4
* Pandas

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
GOOGLE_API_KEY=your_google_api_key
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
GOOGLE_API_KEY = "your_google_api_key"
TAVILY_API_KEY = "your_tavily_api_key"
```

5. Deploy the application.

---

## Future Improvements

* Multi-source report synthesis
* Research report export (PDF/DOCX)
* Citation and reference generation
* Memory-enabled agents
* Support for additional LLM providers
* Advanced source ranking and verification

---

## Author

Raghuvendra Kumar

GitHub: https://github.com/raghuvendra34

---

## Author

Raghuvendra Kumar

GitHub: https://github.com/raghuvendra34
