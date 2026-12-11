"""Week 1 build #2 — same Data Helper agent, rebuilt in LangGraph.

After LangChain Academy Intro to LangGraph Modules 0-1, map your raw loop onto:
  state    -> messages (plus anything else the graph must remember)
  node 1   -> call the model
  node 2   -> run the requested tool
  edge     -> tool requested? go to node 2 : end

TODO:
1. Wrap the 3 functions in tools.py as LangChain tools (@tool, good docstrings —
   the docstring is what the model reads to choose).
2. Build the graph, compile, invoke with the same 10 test prompts.
3. Compare: what did the graph give you that the raw loop didn't?
   Write 3 lines on that in the learning log — that's your interview answer.
"""
