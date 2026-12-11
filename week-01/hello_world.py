"""Session 1 proof: one model call that shows up as a LangSmith trace.

Setup:
  1. Copy .env.example to .env and fill in your keys (never commit .env).
  2. Set a hard spending cap in your provider's dashboard first.
  3. Run:  python hello_world.py
  4. Open LangSmith -> Tracing -> project "agentic-ai-8-weeks".
     You should see this run. That trace is the Session 1 proof.

Works with whichever provider you picked — set MODEL_PROVIDER and
MODEL_NAME in .env (e.g. openai / gpt-4o-mini, anthropic /
claude-haiku-4-5, google_genai / gemini-2.5-flash). Install the matching
package if needed: langchain-openai, langchain-anthropic, or
langchain-google-genai.
"""
import os
import sys

from dotenv import load_dotenv

load_dotenv()

# LangSmith tracing: newer SDKs read LANGSMITH_*; older ones LANGCHAIN_*.
# Accept either in .env, then mirror so the installed version sees it.
for new, old in [("LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2"),
                 ("LANGSMITH_API_KEY", "LANGCHAIN_API_KEY"),
                 ("LANGSMITH_PROJECT", "LANGCHAIN_PROJECT")]:
    value = os.getenv(new) or os.getenv(old)
    if value:
        os.environ[new] = value
        os.environ[old] = value
os.environ.setdefault("LANGSMITH_TRACING", "true")
os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
os.environ.setdefault("LANGSMITH_PROJECT", "agentic-ai-8-weeks")
os.environ.setdefault("LANGCHAIN_PROJECT", "agentic-ai-8-weeks")

PROVIDER_KEYS = {
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "google_genai": "GOOGLE_API_KEY",
}


def main() -> int:
    provider = os.getenv("MODEL_PROVIDER", "openai")
    model_name = os.getenv("MODEL_NAME", "gpt-4o-mini")

    key_var = PROVIDER_KEYS.get(provider)
    if key_var and not os.getenv(key_var):
        print(f"Missing {key_var} in .env — add it and rerun. "
              "Do not paste the key in chat or commit it.")
        return 1
    if not (os.getenv("LANGSMITH_API_KEY") or os.getenv("LANGCHAIN_API_KEY")):
        print("Missing LANGSMITH_API_KEY in .env — the call would run "
              "untraced, and the trace is the point of this step.")
        return 1

    from langchain.chat_models import init_chat_model

    model = init_chat_model(model_name, model_provider=provider)
    reply = model.invoke(
        "Reply with exactly: Session 1 setup works. "
        "Then name one difference between a workflow and an agent."
    )
    print(reply.content)
    print("\nNow check LangSmith -> Tracing -> agentic-ai-8-weeks "
          "for this run. Screenshot or note the run name in your log.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
