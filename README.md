# Multi-Agent AI Research System

A Multi-Agent AI Research System built using LangChain, Groq LLM, Tavily Search, and BeautifulSoup. The system uses specialized AI agents to collaboratively research a topic, gather information from the web, generate a structured report, and provide critical feedback on the generated content.

## Features

* **Search Agent** – Searches the web for recent and reliable information using Tavily Search.
* **Reader Agent** – Scrapes and extracts detailed content from relevant web pages using BeautifulSoup.
* **Writer Chain** – Generates a structured research report based on gathered information.
* **Critic Chain** – Reviews the generated report and provides constructive feedback with a quality score.
* **Interactive Streamlit UI** – Simple web interface for entering research topics and viewing results.

## Tech Stack

* Python
* Streamlit
* LangChain
* Groq (Llama 3.3 70B Versatile)
* Tavily Search API
* BeautifulSoup
* Requests
* Pydantic
* Python Dotenv

## Workflow

1. User enters a research topic.
2. Search Agent gathers relevant information from the web.
3. Reader Agent extracts deeper content from selected sources.
4. Writer Chain generates a comprehensive research report.
5. Critic Chain evaluates the report and suggests improvements.
6. Results are displayed through the Streamlit interface.

## Project Structure

```text
MultiAgentAIResearchSystem/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
├── .env
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone <repository-url>
cd MultiAgentAIResearchSystem

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Run the Application

```bash
streamlit run app.py
```

## Example Use Cases

* Technology Research
* Market Analysis
* Academic Topic Exploration
* Industry Trend Analysis
* AI and Data Science Research

## Future Improvements

* Multi-source content aggregation
* LangGraph-based agent orchestration
* Citation and reference generation
* Research report export (PDF/DOCX)
* Memory-enabled research agents

## Author

Vedant Uplap - BTech CSE