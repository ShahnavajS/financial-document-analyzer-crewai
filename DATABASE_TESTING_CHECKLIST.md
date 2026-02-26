# Database Integration Testing Checklist

## Pre-Flight Checks

- [ ] Python 3.13.1 environment activated (with venv)
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] OpenAI API key set in `.env`: `OPENAI_API_KEY=sk-...`
- [ ] No syntax errors in `database.py`, `models.py`, `main.py`

---

## 1. Database File Creation

```bash
# Start the server
python main.py

# Expected: Server starts, no database errors
# Check that analysis.db file is created:
ls -la analysis.db
# or on Windows:
dir analysis.db
```

✅ Test:
- [ ] `analysis.db` file exists in project root
- [ ] File size > 0 bytes


## 2. Database Schema Verification

```bash
# Inspect database schema
sqlite3 analysis.db ".schema"
```

✅ Test:
- [ ] `users` table exists with columns: id, name, email, created_at
- [ ] `analyses` table exists with columns: id, user_id, file_name, query, analysis_result, status, created_at
- [ ] Foreign key constraint present: user_id → users.id


## 3. API Endpoint - Anonymous User

```bash
# Create a test PDF or text file
echo "Revenue: $1000M, Profit Margin: 20%" > sample_financial.txt

# Test endpoint without user info (anonymous)
curl -F "file=@sample_financial.txt" \
     -F "query=Summarize this financial data" \
     http://localhost:8000/analyze
```

✅ Test:
- [ ] Response includes `"status": "success"`
- [ ] Response includes `"analysis_id": <number>`
- [ ] Response includes `"analysis": {...}` with analysis result
- [ ] Check database:
  ```bash
  sqlite3 analysis.db "SELECT id, name, email FROM users WHERE name='Anonymous';"
  sqlite3 analysis.db "SELECT id, user_id, file_name, status FROM analyses ORDER BY id DESC LIMIT 1;"
  ```
- [ ] Anonymous user created in `users` table
- [ ] New analysis record created with `status="completed"`


## 4. API Endpoint - Named User

```bash
curl -F "file=@sample_financial.txt" \
     -F "query=Identify financial risks" \
     -F "user_name=Alice" \
     -F "user_email=alice@example.com" \
     http://localhost:8000/analyze
```

✅ Test:
- [ ] Response includes `analysis_id`
- [ ] Database shows new user "Alice" created:
  ```bash
  sqlite3 analysis.db "SELECT * FROM users WHERE email='alice@example.com';"
  ```
- [ ] Analysis linked to Alice's user_id


## 5. API Endpoint - Repeat User

```bash
# Submit another analysis from same user (by email)
curl -F "file=@sample_financial.txt" \
     -F "query=Different query" \
     -F "user_name=Bob" \
     -F "user_email=bob@company.com" \
     http://localhost:8000/analyze

# Submit from same user again (same email)
curl -F "file=@sample_financial.txt" \
     -F "query=Another analysis" \
     -F "user_email=bob@company.com" \
     http://localhost:8000/analyze
```

✅ Test:
- [ ] User "Bob" created once (not duplicated)
- [ ] Two analyses linked to same user_id:
  ```bash
  sqlite3 analysis.db "SELECT COUNT(*) FROM users WHERE email='bob@company.com';"
  # Should return: 1
  ```


## 6. Status Tracking

```bash
# View all analysis statuses
sqlite3 analysis.db "SELECT id, file_name, status, created_at FROM analyses;"
```

✅ Test:
- [ ] All statuses are either "pending", "completed", or "failed"
- [ ] Expected: All should show "completed" (unless error occurred)
- [ ] Timestamps are reasonable


## 7. Error Handling - Empty File

```bash
# Try uploading empty file
touch empty.txt
curl -F "file=@empty.txt" http://localhost:8000/analyze
```

✅ Test:
- [ ] Returns HTTP 400: "Uploaded file is empty"
- [ ] Check database - no new analysis record created (or status="failed")


## 8. Error Handling - Invalid File Type

```bash
# Try uploading non-PDF/text file
echo "binary" > fake.bin
curl -F "file=@fake.bin" http://localhost:8000/analyze
```

✅ Test:
- [ ] Returns HTTP 400: "Unsupported file type"
- [ ] No analysis record created


## 9. Error Handling - Missing API Key

```bash
# Remove/clear OPENAI_API_KEY from .env
# Try to start server
python main.py
```

✅ Test:
- [ ] Server refuses to start with error: "OPENAI_API_KEY is missing"
- [ ] No partial database operations


## 10. Database Reset

```bash
# Reset database to clean state
python -c "from database import reset_database; reset_database()"

# Verify tables are empty
sqlite3 analysis.db "SELECT COUNT(*) FROM users; SELECT COUNT(*) FROM analyses;"
```

✅ Test:
- [ ] Both queries return: 0
- [ ] Tables exist but are empty


## 11. Concurrent Operations (Advanced)

```bash
# Start server in one terminal
python main.py

# In another terminal, submit multiple requests in parallel
for i in {1..3}; do
  curl -F "file=@sample_financial.txt" \
       -F "user_email=user$i@test.com" \
       http://localhost:8000/analyze &
done
wait

# Verify results
sqlite3 analysis.db "SELECT COUNT(*) FROM users; SELECT COUNT(*) FROM analyses;"
```

✅ Test:
- [ ] No database locks or crashes
- [ ] All analyses completed successfully
- [ ] Correct count of users and analyses


## 12. Data Persistence Across Restarts

```bash
# Submit an analysis
curl -F "file=@sample_financial.txt" \
     -F "user_email=persistent@test.com" \
     http://localhost:8000/analyze

# Get analysis ID from response (e.g., 5)
# Stop the server (Ctrl+C)

# Restart the server
python main.py

# Query database again - data should still be there
sqlite3 analysis.db "SELECT * FROM analyses WHERE id=5;"
```

✅ Test:
- [ ] Analysis record persists after restart
- [ ] User record is still present


## 13. Code Review Checklist

- [ ] `database.py` < 50 lines (excluding comments)
- [ ] `models.py` < 50 lines (excluding comments)
- [ ] `main.py` changes focused on /analyze endpoint
- [ ] No hardcoded database paths
- [ ] Proper session cleanup with try/finally
- [ ] No authentication logic added
- [ ] No migration system added
- [ ] SQLite file ignored in .gitignore (if applicable)


## 14. Documentation Review

- [ ] README includes "Database Integration" section
- [ ] Database schema explained
- [ ] Query examples provided (CLI and Python)
- [ ] Reset instructions included
- [ ] All database files documented in project structure


---

## Final Sign-Off

- [ ] All 14 test areas pass
- [ ] Code is clean and readable
- [ ] No breaking changes to existing /analyze endpoint
- [ ] Database is optional for basic usage (works without user info)
- [ ] Project is production-ready with database integration

**Status:** ✅ Ready for integration
