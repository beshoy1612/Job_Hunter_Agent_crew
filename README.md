# AI Job Hunter Agent (CrewAI)

A multi-agent system that reads your CV, GitHub and LinkedIn, searches job boards for matching roles, scrapes and verifies the listings, scores how well each one fits you, and sends the best matches to Telegram or WhatsApp.

## Two crews
**Discovery crew** (`Src/Crew/Discovery_Crew`)
- Candidate Profile Analyst: builds a profile from the CV, GitHub API and LinkedIn
- Technical Job Search Keyword Strategist: generates search keywords
- Technical Job Discovery Specialist: searches job sites (Tavily)
- Job Listing Extraction and Verification Specialist: scrapes each posting (ScrapeGraphAI) and checks freshness (default max age is set in `Guardrails.py`)

**Decision crew** (`Src/Crew/Decision_Crew`)
- Job Fit Analyst: scores each job (technical skills, experience level, responsibilities, career relevance, location/work mode)
- Job Notification Specialist: sends the shortlist via Telegram and/or WhatsApp

Intermediate results are saved as JSON in `output/` (profile analysis, search results, job fit, final list).

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env
```

```bash
cd Src
python main.py     # edit main.py to choose run() (discovery) or run_decision()
```

## Stack
Python, CrewAI, Tavily, ScrapeGraphAI, GitHub API, Telegram Bot API, WhatsApp Cloud API, Pydantic, YAML agent/task configs.

## Limitations
- Scraping depends on third-party APIs and site structure.
- Fit scores come from an LLM, so check them yourself.
