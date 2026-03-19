<!-- Copilot / AI agent guidance for this repository -->
# Copilot instructions — ChatModel

Purpose
- This repo is a small LangChain-based prototype that demonstrates constructing and invoking an LLM from a single script. Keep edits minimal and focused; treat the codebase as a prototype rather than a full app.

Quick architecture (big picture)
- Single primary module: `ChatModel/1_chat_model_starter.py` — it:
  - Loads environment variables via `python-dotenv` (`.env` or `OPENAI_API_KEY`).
  - Instantiates `ChatOpenAI` from `langchain_openai` with a `model` string.
  - Calls `llm.invoke(...)` directly and prints the result.
- No services, no web server, no test harness or packaging present — it's a runnable script.

Key files to reference
- `ChatModel/1_chat_model_starter.py` — entry/example usage. Use this for examples when editing or creating additional scripts.
- `.env` (expected pattern) — not present in repo; agent should assume secrets come from `OPENAI_API_KEY`.

Project-specific conventions & patterns
- Secrets: `OPENAI_API_KEY` is loaded from environment or `.env`. Do NOT hardcode API keys into source files; prefer `.env` or CI secrets.
- Model selection: the `model` is passed as a plain string to `ChatOpenAI(...)` in the starter file. If altering model behavior, update that argument and ensure callers/examples reflect the change.
- Simplicity: changes should preserve the script-style execution pattern (top-level instantiation + direct `invoke`). If you refactor into functions/modules, keep a minimal runnable example in `ChatModel/`.

How to run (concrete examples)
- Create a `.env` file in repo root containing:

  OPENAI_API_KEY=sk-...

- Or set it in Windows `cmd.exe` before running:

  set OPENAI_API_KEY=your_api_key_here
  python ChatModel\1_chat_model_starter.py

- Dependencies (install locally):

  pip install python-dotenv langchain-openai

Replace package names if your environment uses alternative packaging — follow the imports in `ChatModel/1_chat_model_starter.py`.

Integration points & external deps
- `langchain_openai` — the code uses this adapter to call the LLM.
- `python-dotenv` — used to load `.env` files.
- Environment: the runtime behavior depends on `OPENAI_API_KEY` and the model string.

Editing guidance for agents
- Preserve secrets handling. If adding examples, use placeholder values like `OPENAI_API_KEY=REDACTED`.
- Keep changes small and focused. If adding a new module, place it inside `ChatModel/` and include a short example run command in the repo README or the starter file.
- If you change LLM usage (method names, sync → async), update all examples in `ChatModel/` to avoid confusing future readers.

PR guidance
- Small, single-purpose PRs are preferred. Include:
  - What changed and why (1–2 sentences)
  - How to run the new/changed script (the exact `python` command and env setup)
  - Any new dependencies added to the repo (list them in a top-level `requirements.txt` if you add several)

Safety and secrets
- Never commit `.env` with real API keys. Use `.gitignore` to exclude `.env`.

If you find an existing `.github/copilot-instructions.md` when updating
- Merge any unique, actionable guidance into this file. Preserve any repo-specific run commands, environment notes, or CI details.

Questions an agent should ask before making changes
- Is the goal to keep the project a minimal demo or to expand into a packaged library/app?
- Should I add a `requirements.txt` or keep dependencies ad-hoc?

Contact
- If unsure, open a draft PR and request reviewer feedback rather than making large refactors.
