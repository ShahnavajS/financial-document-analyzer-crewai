# Financial Document Analyzer 🔍

A lightweight FastAPI service powered by CrewAI agents to analyze corporate financial documents. The project accepts PDF or text files, processes them through a multi-agent workflow, and returns structured JSON insights including key metrics, risk assessments, and executive summaries.

---

## 🚀 Features

- **Multi-agent architecture** using CrewAI agents for:
  - Document verification
  - Financial analysis
  - Risk assessment
  - Insight summarization
- **Deterministic LLM configuration** (`temperature=0`) for reproducible outputs
- **Robust error handling** for invalid uploads, missing API keys, and malformed LLM responses
- **Simple HTTP API** (`/analyze`) with file upload and query parameter
- **Output persistence**: results saved to `outputs/` folder as timestamped JSON


## 📁 Project Structure

```
financial-document-analyzer-debug/
├─ agents.py              # CrewAI agents and LLM initialization
├─ main.py                # FastAPI server, endpoints, helper functions
├─ task.py                # CrewAI Task definitions for analysis and risk
├─ tools.py               # Utility tools (PDF reader, search fallback)
├─ requirements.txt       # Python dependencies
├─ .env                   # Local environment variables (not checked-in)
├─ .env.example           # Template for required variables
├─ README.md              # This document
├─ BUG_LOG.md             # Historical bug / migration notes
├─ outputs/               # Generated JSON analysis files
├─ data/                  # Temporary storage of uploaded files
├─ ...                   # additional support files (e.g., MIGRATION_GROQ_TO_OPENAI.md)
```

> **Note:** Test files and extraneous data have been removed for a clean submission.


## 🛠️ Setup Instructions

1. **Clone the repository** to your local machine.

2. **Create a Python environment** (venv/conda) and activate it:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # or
   source venv/bin/activate      # macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create an `.env` file** based on `.env.example` and add your OpenAI API key:
   ```ini
   OPENAI_API_KEY=sk-...
   ```

5. **Start the FastAPI server**:
   ```bash
   python main.py
   ```
   The API will be available at `http://localhost:8000`.

6. **Use the `/analyze` endpoint** (via curl, Postman, or browser) to upload a PDF/text file
   and provide an optional `query` form field.

   Example with curl:
   ```bash
   curl -F "file=@path/to/your/document.pdf" -F "query=Summarize financials" http://localhost:8000/analyze
   ```


## 🔐 Environment Variables
See `.env.example`. At minimum, define:

- `OPENAI_API_KEY` – your OpenAI API key (required)

The application will refuse to start if the key is missing.


## 🧩 How It Works

1. **Request Handling**: `main.py` exposes a POST `/analyze` endpoint that accepts a file and query.
2. **Validation**: File type and contents are checked; non-PDF/text or empty uploads are rejected.
3. **Crew Execution**: Workers defined in `agents.py` and tasks in `task.py` collaborate sequentially
   to verify the document, extract metrics, assess risks, and summarize insights.
4. **Output Processing**: The AI output is validated as JSON; malformed results are annotated.
5. **Persistence**: Results are saved to `outputs/analysis_<filename>_<timestamp>.json`.
6. **Response**: A JSON summary including status, analysis, and path to saved file is returned.


## 📝 Design Considerations

- Deterministic LLM output is enforced for reproducibility using `temperature=0`.
- Validations guard against missing or invalid inputs and edge cases.
- Debug prints have been removed; errors are handled gracefully with HTTPExceptions.
- The system is intentionally minimal; additional agents or tools can be added in the
  respective modules.


## 🧪 Testing

No automated tests are included in this submission (prior test files were removed). To
manually test:

1. Start the server (`python main.py`).
2. Use curl/HTTP client to POST documents as shown above.
3. Inspect the `outputs/` folder for JSON results. Open the files to confirm structure.


## 📦 Dependencies
See `requirements.txt` for the full list. At minimum, the service requires:

- `crewai` (0.130.0)
- `fastapi`
- `uvicorn` (installed transitively by FastAPI)
- `langchain-openai`
- `openai`
- `python-dotenv`
- `pdfplumber` (for PDF reading)


## 🧾 Bug Log & Migration History
See [BUG_LOG.md](BUG_LOG.md) and [MIGRATION_GROQ_TO_OPENAI.md](MIGRATION_GROQ_TO_OPENAI.md) for
past issues and their resolutions.


## 💬 License & Attribution
This sample project is provided "as is" for demonstration and educational purposes.
OpenAI resources used under their respective terms of service.


---

Enjoy analyzing financial documents with your CrewAI-powered service! 😊
