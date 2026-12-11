# Week 1 — Foundations and your first agent

## Learn (in this order, don't add a second course)
1. Hugging Face AI Agents Course, Unit 0 + Unit 1 — tools, thoughts, actions, observations, agent loop
   https://huggingface.co/learn/agents-course/en/unit0/introduction
2. Anthropic — Building Effective Agents — workflows vs agents, 5 workflow patterns
   https://www.anthropic.com/engineering/building-effective-agents
3. LangChain Academy — Introduction to LangGraph, Modules 0–1 — graphs, nodes, state
   https://academy.langchain.com/courses/intro-to-langgraph
4. Optional if time: DeepLearning.AI Agentic AI (Andrew Ng), audit free — reflection, tool use, planning

## Build — Data Helper agent, 3 tools
- `run_sql(query)` — read-only SQL against a sample SQLite DB
- `get_schema(table)` — look up a table's columns/types
- `calculate(expression)` — safe arithmetic

Build it twice:
1. Raw Python: one loop, no framework (see `raw_agent.py` scaffold)
2. LangGraph: same tools, graph + state (see `langgraph_agent.py` scaffold)
The comparison is the lesson.

## Done when
- [ ] LangGraph version answers the 10 prompts in `test_prompts.md`
- [ ] Picks the right tool at least 9/10 times
- [ ] You can explain out loud, in 2 minutes: workflow vs agent, and raw loop vs graph
- [ ] Code pushed to GitHub repo `agentic-ai-8-weeks`, learning log updated

## Session plan
- Session 1 (setup, ~90 min): accounts, repo, venv, API key + spending cap, LangSmith tracing on
- Session 2 (learn, ~2 hrs): HF Unit 0+1, Anthropic post
- Session 3 (build raw, ~2 hrs): tools + raw loop, run test prompts
- Session 4 (build LangGraph, ~2–3 hrs): LangGraph Modules 0–1, rebuild, re-run prompts, log results
