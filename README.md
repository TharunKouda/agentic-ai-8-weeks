# AI Engineering Learning — Tracker

Started: Fri Dec 11, 2026
Plan: Free 8-Week Agentic AI Plan (LangGraph main stack, Data Pipeline Agent capstone)
Chat: "AI Engineering Learning" side chat — progress, reviews, and next steps live there.

## Progress
| Week | Build | Done check | Status |
|---|---|---|---|
| 1 | Tool-calling Data Helper agent: raw Python, then LangGraph | 3 tools, 10 test prompts, right tool ≥9/10; explain workflow vs agent in 2 min | Started Dec 11 |
| 2 | RAG agent over own docs, LangSmith traced | 15 questions, citations + traces | Not started |
| 3 | Hybrid search + reranking + query rewriting | Beats Week 2 on 20-question set | Not started |
| 4 | Eval harness, golden dataset | One-command scores, before/after numbers | Not started |
| 5 | Memory + MCP server | Fresh client calls tools via MCP | Not started |
| 6 | Multi-agent system + human approval | 5 end-to-end tasks, correct handoffs | Not started |
| 7 | Guardrails, routing, caching, cost dashboard | ≥8/10 injection tests handled, cost/task cut | Not started |
| 8 | Deployed Data Pipeline Agent + interview prep | Live URL + README + demo + 20 answers | Not started |

## Learning log
### 2026-12-11 — Week 1 started
- Built:
- What broke:
- Would do differently:

### Session 1 complete - Dec 11, 2026
- Built: accounts, repo, venv with verified packages, .env keys, first Gemini call (gemini-3.5-flash-lite).
- What broke: packages installed into system Python first; gemini-2.5-flash retired for new users.
- Differently: verify pip show Location, not just imports; keys only in .env; model name in config, not code.
