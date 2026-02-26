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
├─ database.py            # SQLAlchemy setup (engine, sessions, tables)
├─ models.py              # ORM models (User, Analysis)
├─ requirements.txt       # Python dependencies
├─ .env                   # Local environment variables (not checked-in)
├─ .env.example           # Template for required variables
├─ README.md              # This document
├─ BUG_LOG.md             # Historical bug / migration notes
├─ analysis.db            # SQLite database (auto-created on first run)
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


## 🗄️ Database Integration

The analyzer now includes SQLite database support for persistence and audit trails.

### Why Database?
Storing analyses enables:
- **Audit trail**: Track all document analyses with timestamp and user info
- **Future features**: Build reporting dashboards, batch processing, or analysis history
- **Simple persistence**: No external services needed; SQLite file stays with your project


### What Gets Stored?

**Users Table:**
- User ID, name, email, creation timestamp
- Automatically created on first analysis (or provide name/email explicitly)

**Analyses Table:**
- Analysis ID, associated user, file name, query, full analysis result, status, timestamp
- Status values: `pending` (saved before processing), `completed` (analysis done), `failed` (error occurred)


### How to Use

**With user info:**
```bash
curl -F "file=@document.pdf" -F "query=Analyze this" \
     -F "user_name=John" -F "user_email=john@example.com" \
     http://localhost:8000/analyze
```

**Without user info (anonymous):**
```bash
curl -F "file=@document.pdf" http://localhost:8000/analyze
```

The response includes `analysis_id` so you can later query the database directly if needed.


### How to Inspect the Database

**Option 1: SQLite CLI**
```bash
sqlite3 analysis.db
sqlite> SELECT * FROM users;
sqlite> SELECT id, file_name, status, created_at FROM analyses;
sqlite> SELECT * FROM analyses WHERE id=1\G  -- See full analysis result
```

**Option 2: Python**
```python
from database import get_db_session
from models import User, Analysis

with get_db_session() as db:
    users = db.query(User).all()
    analyses = db.query(Analysis).filter(Analysis.status == "completed").all()
    for a in analyses:
        print(f"{a.file_name}: {a.status}")
```

**Option 3: View SQLite file with GUI tools**
- Download [DB Browser for SQLite](https://sqlitebrowser.org/) for visual inspection


### How to Reset the Database

**Delete the database file:**
```bash
rm analysis.db
```
The database and tables will be automatically recreated on the next API request.

**Or reset programmatically:**
```python
from database import reset_database
reset_database()  # Drop all tables and recreate empty schema
```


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
- `sqlalchemy` (for database ORM)


## 🧾 Bug Log & Migration History
See [BUG_LOG.md](BUG_LOG.md) and [MIGRATION_GROQ_TO_OPENAI.md](MIGRATION_GROQ_TO_OPENAI.md) for
past issues and their resolutions.


## 💬 License & Attribution
This sample project is provided "as is" for demonstration and educational purposes.
OpenAI resources used under their respective terms of service.


---

Enjoy analyzing financial documents with your CrewAI-powered service! 😊
