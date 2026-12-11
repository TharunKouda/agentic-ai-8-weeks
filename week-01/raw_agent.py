"""Week 1 build #1 — tool-calling agent in raw Python, no framework.

The loop you are learning (HF Agents Course Unit 1):
  thought -> action (tool call) -> observation -> thought -> ... -> final answer

TODO:
1. Describe the 3 tools to the model (name, description, arguments).
2. Send user prompt; if model requests a tool, run it from tools.TOOLS.
3. Feed the observation back; repeat until model gives a final answer
   (cap iterations, e.g. 5, so a confused agent can't loop forever).
4. Print each thought/action/observation — that trace is the lesson.
5. Run the 10 prompts in test_prompts.md and score tool choice.
"""
from tools import TOOLS  # noqa: F401


def run_agent(prompt: str) -> str:
    raise NotImplementedError


if __name__ == "__main__":
    print(run_agent("How many orders were placed in total?"))
