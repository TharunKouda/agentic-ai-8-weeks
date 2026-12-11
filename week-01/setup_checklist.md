# Week 1, Session 1 — Setup (~90 min)

## Accounts (free)
- [ ] Hugging Face
- [ ] LangChain / LangSmith (tracing on from first run)
- [ ] GitHub — create repo `agentic-ai-8-weeks`, folder per week (`week-01/`, ...)
- [ ] Kaggle

## Local environment
- [ ] Python 3.11+ (`python --version`)
- [ ] Virtual environment created and activated
- [ ] Install: `pip install langgraph langchain langchain-openai llama-index mcp python-dotenv`
      (swap langchain-openai for your model provider if different)
- [ ] `pip freeze > requirements.txt`

## Model API key
- [ ] One provider chosen, hard monthly spending cap set ($20–40 total for 8 weeks)
- [ ] Key in `.env` / environment variable — never in code, never committed
- [ ] `.gitignore` includes `.env`, `__pycache__/`, `.venv/`

## Proof setup works
- [ ] Copy `.env.example` to `.env`, fill in provider + LangSmith keys (`.gitignore` already covers `.env`)
- [ ] Run `python hello_world.py` — one model call returns a response
- [ ] That run appears as a trace in LangSmith (project `agentic-ai-8-weeks`)
- [ ] First commit pushed; README learning log started (date, built, broke, differently)
