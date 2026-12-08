# ResearchMind — Multi-Agent AI Research System

ResearchMind is a Python research assistant that combines web search, page scraping, report writing, and critique in a four-step AI workflow. Use the Streamlit interface for an interactive experience or run the same workflow from the command line.

## Features

- **Search Agent:** Finds recent web results with Tavily.
- **Reader Agent:** Selects a relevant result and extracts page text.
- **Writer Chain:** Produces a structured report with findings, a conclusion, and sources.
- **Critic Chain:** Reviews the report and returns a score, strengths, and suggested improvements.
- **Streamlit UI:** Shows pipeline progress and results, with an option to download the report as Markdown.
- **CLI:** Run a research topic directly in the terminal.

## How it works

1. The Search Agent searches for reliable, recent information about the topic.
2. The Reader Agent chooses a relevant URL from the search results and scrapes its content.
3. The Writer Chain combines the search and scraped content into a report.
4. The Critic Chain evaluates the report and provides feedback.

## Requirements

- Python 3.10 or later
- A [Groq API key](https://console.groq.com/keys)
- A [Tavily API key](https://app.tavily.com/)

## Setup

### 1. Clone the repository

```powershell
git clone https://github.com/Muqtarali/Multi-Agent-AI-Research-System.git
cd Multi-Agent-AI-Research-System
```

### 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure API keys

Copy `.env.example` to `.env` and replace the placeholder values with your own keys:

```powershell
Copy-Item .env.example .env
```

The required variables are:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Keep `.env` private. It is excluded from Git; do not commit or share your real API keys.

## Run the application

### Streamlit web interface

```powershell
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser, enter a research topic, and select **Run Research Pipeline**. The app displays search results, scraped content, the final report, and critic feedback. Download the report using the Markdown download button.

### Command-line interface

```powershell
python pipline.py
```

Enter a topic when prompted. The script prints the search results, scraped content, report, and critic feedback to the terminal.

## Project structure

```text
.
├── agents.py        # Search and reader agents; writer and critic chains
├── app.py           # Streamlit user interface and research workflow
├── pipline.py       # Command-line research workflow
├── tool.py          # Tavily search and web-page scraping tools
├── requirements.txt # Python dependencies
├── .env.example     # API-key template (copy to .env)
└── .gitignore       # Excludes local environment files and caches
```

## Configuration and notes

- The language model is configured in `agents.py` and currently uses `openai/gpt-oss-20b` through the Groq integration.
- Tavily search returns up to five results. The Reader Agent scrapes a selected page; some websites may block automated requests or return limited content.
- Search results and generated reports depend on the availability and quality of external websites and AI services.
- Never put API keys directly in source code or commit them to Git.

## Troubleshooting

- **Missing API key:** Check that `.env` exists in the project root and contains valid `GROQ_API_KEY` and `TAVILY_API_KEY` values.
- **Dependency/import error:** Activate the virtual environment and reinstall dependencies with `python -m pip install -r requirements.txt`.
- **Search or model request fails:** Verify your API keys, account access, network connection, and provider service status.
- **A page cannot be scraped:** Try another topic or source; individual websites can deny or limit scraping.
