# Bug Log & Migration History

This file tracks the main issues discovered during development and how they were resolved.

---

## ✅ Resolved Issues

- **Groq integration instability**
  - **Symptom:** Frequent rate limits and model switching warnings; inconsistent LLM behaviour.
  - **Fix:** Migrated back to OpenAI (`gpt-4o-mini`). Added `langchain-openai` dependency, updated `agents.py`, `main.py`, `.env`.

- **Missing or invalid API key**
  - **Symptom:** Application crashed silently or produced runtime errors if environment variable absent.
  - **Fix:** Added explicit check during startup (`agents.py`) and returned clear `RuntimeError`. Endpoint also validates and refuses to start.

- **Non-deterministic LLM outputs**
  - **Symptom:** Results varied across runs, making testing unreliable.
  - **Fix:** Set `temperature=0` in `ChatOpenAI` initialization to force deterministic responses.

- **Debug prints and noisy logging**
  - **Symptom:** Debug messages cluttered output during normal operation.
  - **Fix:** Removed print statements from `agents.py` and other modules; used return values only.

- **Upload handling bugs**
  - **Symptom:** Saving uploaded files without error checking, missing file types, empty uploads allowed.
  - **Fix:** Added comprehensive validation in `/analyze` endpoint: file presence, type whitelist (`.pdf`, `.txt`), non-empty content, query defaulting.

- **Error while saving analysis results**
  - **Symptom:** Uncaught exceptions in `save_analysis_results` could crash server.
  - **Fix:** Wrapped file operations in try/except; directory creation ensured and errors logged gracefully.

- **Malformed LLM output parsing**
  - **Symptom:** Non-JSON output from crew agents caused failures when client expected JSON.
  - **Fix:** Validate `response_str` with `json.loads`; if invalid, annotate response with error details.

- **Residual test files and unnecessary dependencies**
  - **Symptom:** Workspace cluttered by sample/test files and heavy requirements list.
  - **Fix:** Removed test scripts, cleaned `requirements.txt` where possible, documented minimal dependency set.


## 📁 Migration Document
Refer to `MIGRATION_GROQ_TO_OPENAI.md` for an exhaustive narrative of the Groq migration steps.


## 📝 Notes for Future Development
- Consider adding automated unit/integration tests for core functionality.
- Add logging instead of `print` statements for better observability.
- Remove Google API dependencies in `requirements.txt` if not required.
- Introduce CI checks to catch missing environment variables early.
