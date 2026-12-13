# Week 1, Session 1 — Summary (Fri Dec 11, 2026)

Goal: set up the workshop for the 8-week Agentic AI plan and prove the full
chain works — code -> model API -> LangSmith trace -> GitHub.
Result: COMPLETE. Repo live at github.com/TharunKouda/agentic-ai-8-weeks,
first commit aab14c2 on main. Model: Google Gemini free tier,
gemini-3.5-flash-lite. Machine: Windows, Python 3.12.0, Git 2.43.0.

---

## Step 1 — Accounts (browser, no commands)

Registered: GitHub (TharunKouda), Hugging Face, LangSmith, Kaggle.
Verified via inbox: GitHub Google-identity link 2:54 PM CT, Hugging Face
email-confirmation 2:56 PM CT (confirmation link to click).

```powershell
python --version   # Python 3.12.0
git --version      # git version 2.43.0.windows.1
```
What they do: print installed versions. Proves Python 3.11+ and Git exist
before building anything on them. Both were fine, no installs needed.

## Step 2 — GitHub repo

Created public empty repo `agentic-ai-8-weeks` on github.com/new
(no README/.gitignore/license, so the first push is clean).

```powershell
cd C:\Users\tharu
mkdir projects
cd projects
git clone https://github.com/TharunKouda/agentic-ai-8-weeks.git
cd agentic-ai-8-weeks
mkdir week-01
```
- `cd` — change directory; every later command runs relative to here.
- `mkdir` — create a folder (projects home, then the week-01 folder).
- `git clone <url>` — download the repo and link the local folder to
  GitHub as remote `origin`, so `git push` knows where to send commits.

## Step 3 — Python environment + packages

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install langgraph langchain langchain-openai langchain-anthropic langchain-google-genai llama-index mcp python-dotenv
pip freeze > requirements.txt
python -c "import langgraph, langchain; print('imports ok')"
```
- `python -m venv .venv` — create an isolated Python environment for this
  project only, in `.venv/`. Packages installed here cannot clash with
  other projects; delete the folder to start clean.
- `Activate.ps1` — switch this terminal into the venv. Proof: prompt
  starts with `(.venv)`. Must be re-run in every new terminal.
  (If blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
  allows scripts in this terminal only, then activate again.)
- `pip install ...` — download libraries: LangGraph (agent graphs, main
  stack), LangChain (model/tool glue), provider connectors
  (OpenAI/Anthropic/Google), LlamaIndex (Week 2 RAG), mcp (Week 5 MCP
  server), python-dotenv (load keys from .env).
- `pip freeze > requirements.txt` — write exact installed versions to a
  file committed to GitHub, so anyone can recreate the setup exactly.
- `python -c "..."` — run a one-line Python smoke test: import the
  libraries and print. Proves *some* Python can find them (see catch below).

### The catch (found by checking, Step 5 prep)
```powershell
pip show langgraph langchain llama-index mcp python-dotenv | Select-String '^(Name|Version|Location):'
# WARNING: Package(s) not found: ...
```
- `pip show <pkg>` — show a package's version and install Location.
- `| Select-String 'pattern'` — pipe output through a filter, keep only
  lines matching the pattern (Name/Version/Location).
Diagnosis: the first install ran without the venv active, so packages went
into system Python; `imports ok` passed because system Python found them.
Fix — reinstall with the venv active, using `python -m pip` (pip belonging
to the running Python, guaranteed):
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install langgraph langchain langchain-openai langchain-anthropic langchain-google-genai llama-index mcp python-dotenv
python -m pip freeze | Out-File -Encoding utf8 requirements.txt
pip show langgraph langchain llama-index mcp python-dotenv | Select-String '^(Name|Version|Location):'
```
- `Out-File -Encoding utf8` — write output to a file as UTF-8 (plain `>`
  in Windows PowerShell writes UTF-16, which makes messy git diffs).
Verified Locations all `...\.venv\Lib\site-packages`:
langgraph 1.3.2, langchain 1.6.0, llama-index 0.14.26, mcp 2.3.0,
python-dotenv 1.2.4. Lesson: `imports ok` proves some Python finds the
packages; `pip show` Location proves it is this project's Python.

## Step 4 — API keys in .env

Created keys in browser: Gemini (aistudio.google.com/apikey, free tier, no
billing enabled so it cannot charge) and LangSmith
(smith.langchain.com -> Settings -> API Keys).
Incident: the first Gemini key was pasted into chat. It was deleted in AI
Studio and replaced with a new key before any calls. A key in chat, a
screenshot, or a repo is a key anyone can use as you — revoke and replace.
Google's sample `curl` test was not run (bash syntax; hello_world.py does
the same test with tracing).

```powershell
notepad .env
```
Create/edit `.env` in the repo root with (values never shared/committed):
MODEL_PROVIDER, MODEL_NAME, GOOGLE_API_KEY, LANGSMITH_TRACING,
LANGSMITH_API_KEY, LANGSMITH_PROJECT. No quotes, no spaces around `=`.

```powershell
@"
.env
.venv/
__pycache__/
*.db
"@ | Set-Content .gitignore
git status --short
```
- `@"..."@` — PowerShell here-string: multi-line text as one value.
- `Set-Content .gitignore` — write that text to the .gitignore file,
  listing paths Git must never commit (secrets, venv, caches, databases).
- `git status --short` — list changed/untracked files, one per line
  (`??` = untracked). Proof of protection: `.env` absent from the list.

Safe key check (prints True/False, never the values):
```powershell
$lines = Get-Content .env
"GOOGLE_API_KEY set: " + [bool]($lines -match '^GOOGLE_API_KEY=\S+')
"LANGSMITH_API_KEY set: " + [bool]($lines -match '^LANGSMITH_API_KEY=\S+')
```
- `Get-Content .env` — read file lines into a variable.
- `-match '^KEY=\S+'` — regex: line starting with KEY= plus non-space
  characters (a value is present). `[bool]` converts to True/False.

Environment proof:
```powershell
python -c "import sys; print(sys.prefix)"
# C:\Users\tharu\projects\agentic-ai-8-weeks\.venv
```
`sys.prefix` is the active Python's home; ending in `.venv` proves the
project Python is running, not system Python.

## Step 5 — First model call + LangSmith trace

```powershell
Expand-Archive "$HOME\Downloads\week-01-starter.zip" -DestinationPath "$env:TEMP\week01" -Force
Get-ChildItem "$env:TEMP\week01\ai-engineering-learning\week-01" -Force | Copy-Item -Destination .\week-01\ -Recurse -Force
Copy-Item "$env:TEMP\week01\ai-engineering-learning\README.md" .\README.md
ls -Force week-01
python week-01\hello_world.py
```
- `Expand-Archive` — unzip. `$HOME` = C:\Users\tharu, `$env:TEMP` = temp
  folder, `-Force` = overwrite if present.
- `Get-ChildItem -Force | Copy-Item` — list files including dotfiles
  (.env.example, .gitignore) and copy them into week-01.
  (First attempt used the old zip without hello_world.py; file timestamps
  exposed it. Re-downloaded the updated zip.)
- `ls -Force` — list folder contents including dotfiles.
- `python week-01\hello_world.py` — run the script: load .env, call
  Gemini via LangChain, LangSmith records the trace.

First run failed with 404: gemini-2.5-flash no longer available to new
users; the error named the replacement. Lesson: read the last line of a
traceback first; the 60 lines above are library internals.
Fix — one config line, no code change (why model name lives in .env):
```powershell
(Get-Content .env) -replace '^MODEL_NAME=.*', 'MODEL_NAME=gemini-3.5-flash-lite' | Set-Content .env
Get-Content .env | Select-String 'MODEL'
python week-01\hello_world.py
```
- `-replace 'pattern','replacement'` — regex find/replace on each line.
Success output: "Session 1 setup works." plus workflow vs agent difference,
returned as LangChain content blocks (list of dicts), not a plain string —
agent code must handle that format. LangSmith trace confirmed visible in
project agentic-ai-8-weeks.

## Step 6 — First commit + push

```powershell
Add-Content README.md "`n### Session 1 complete - Dec 11, 2026`n- Built: ...`n- What broke: ...`n- Differently: ..."
git status --short
git add .gitignore requirements.txt README.md week-01
git status --short
git commit -m "Week 1 Session 1: setup, venv, Gemini hello-world with LangSmith tracing"
git push -u origin HEAD
```
- `Add-Content` — append text to a file (`\`n` = newline in PowerShell).
  The learning log: built / broke / differently. Interviewers read this.
- `git add <paths>` — stage files for the next commit. CRLF warnings are
  harmless Windows line-ending notices.
- Second `git status` — verify staged list (`A` = added): code and docs
  only, no .env, no .venv. Always read this before committing.
- `git commit -m "msg"` — snapshot staged files into local history.
  Result: root-commit aab14c2, 12 files, 398 insertions.
- `git push -u origin HEAD` — upload commits to GitHub; `-u` links local
  branch to origin/main so future pushes are just `git push`.

First push failed: "Password authentication is not supported" — GitHub
removed password Git auth. Fix:
```powershell
git config --global credential.helper manager
git push -u origin HEAD
```
- `git config --global credential.helper manager` — use Git Credential
  Manager for all repos: browser sign-in once, token stored securely by
  Windows, reused after.
Push succeeded: new branch HEAD -> main, tracking origin/main.

---

## Lessons from Session 1
1. Verify location, not just success: `pip show` Location > `imports ok`.
2. Keys only in .env; exposed key = delete and replace, immediately.
3. Model names retire; keep them in config (.env), fix in one line.
4. Read the last line of a traceback first.
5. Read `git status` before every commit; absence of .env is the proof.
6. GitHub Git auth is browser/token via credential manager, not password.

## Next: Session 2 (learn, ~2 hrs)
Hugging Face Agents Course Unit 0 + Unit 1; Anthropic "Building Effective
Agents". Then Session 3: raw Python Data Helper agent (run_sql, get_schema,
calculate).
