from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import json
from datetime import datetime

from crewai import Crew, Process
from agents import financial_analyst, risk_assessor, document_verifier, insight_summarizer, llm
from task import analyze_financial_document, assess_financial_risks, verify_financial_document, summarize_financial_insights, generate_executive_summary
from database import create_tables, get_db_session
from models import User, Analysis

# Ensure environment variables are loaded
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="Financial Document Analyzer")

# Initialize database tables on startup
create_tables()

def save_analysis_results(analysis_result: str, query: str, file_name: str):
    """Save analysis results to outputs folder with timestamp"""
    try:
        # Ensure outputs directory exists with absolute path
        output_dir = os.path.abspath("outputs")
        os.makedirs(output_dir, exist_ok=True)
        
        # Create timestamp for file naming
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Clean filename - handle both simple names and paths
        if '/' in file_name or '\\' in file_name:
            clean_filename = file_name.split('/')[-1].split('\\')[-1]
        else:
            clean_filename = file_name
        
        # Remove extension and sanitize
        clean_filename = clean_filename.split('.')[0] if '.' in clean_filename else clean_filename
        # Remove any invalid filename characters
        clean_filename = "".join(c for c in clean_filename if c.isalnum() or c in ('-', '_'))
        
        # Save as JSON with absolute path
        output_file = os.path.join(output_dir, f"analysis_{clean_filename}_{timestamp}.json")
        
        output_data = {
            "timestamp": timestamp,
            "query": query,
            "file_analyzed": file_name,
            "analysis_result": str(analysis_result),
            "status": "completed"
        }
        
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        # logging rather than debug prints
        return output_file
    except Exception as e:
        # gracefully report error but do not crash
        print(f"✗ Error saving analysis results: {str(e)}")
        return None

def run_crew(query: str, file_path: str="data/sample.pdf"):
    """Run comprehensive financial analysis crew"""
    financial_crew = Crew(
        agents=[financial_analyst, risk_assessor, document_verifier, insight_summarizer],
        tasks=[verify_financial_document, analyze_financial_document, assess_financial_risks, summarize_financial_insights, generate_executive_summary],
        process=Process.sequential,
        verbose=True
    )
    
    result = financial_crew.kickoff(inputs={'query': query, 'file_path': file_path})
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document"),
    user_name: str = Form(default=None),
    user_email: str = Form(default=None)
):
    """Analyze financial document and provide comprehensive analysis"""
    # basic validation first
    if not file or not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")
    if file.content_type not in ("application/pdf", "text/plain"):
        # allow common pdf/text types
        raise HTTPException(status_code=400, detail=f"Unsupported file type: {file.content_type}")

    file_id = str(uuid.uuid4())
    # preserve the original file extension
    file_ext = file.filename.split('.')[-1] if '.' in file.filename else 'pdf'
    file_path = f"data/financial_document_{file_id}.{file_ext}"
    
    # Database session for this request
    with get_db_session() as db:
        try:
            # Get or create user based on provided info
            user = None
            if user_name or user_email:
                # Try to find existing user by email or name
                if user_email:
                    user = db.query(User).filter(User.email == user_email).first()
                elif user_name:
                    user = db.query(User).filter(User.name == user_name).first()
                
                # Create new user if not found
                if not user:
                    user = User(name=user_name, email=user_email)
                    db.add(user)
                    db.commit()
            else:
                # Create anonymous user
                user = User(name="Anonymous", email=None)
                db.add(user)
                db.commit()
            
            # Create Analysis record with pending status
            analysis = Analysis(
                user_id=user.id,
                file_name=file.filename,
                query=query,
                status="pending"
            )
            db.add(analysis)
            db.commit()
            analysis_id = analysis.id
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
        
        try:
            # Ensure data directory exists
            os.makedirs("data", exist_ok=True)
            
            # Save uploaded file
            with open(file_path, "wb") as f:
                content = await file.read()
                if not content:
                    raise HTTPException(status_code=400, detail="Uploaded file is empty")
                f.write(content)
            
            # Validate query
            if not query:
                query = "Analyze this financial document for investment insights"
            query = query.strip()
                
            # Process the financial document with all analysts
            result = run_crew(query=query, file_path=file_path)
            response_str = str(result)

            # check that output is valid JSON
            try:
                json.loads(response_str)
            except Exception:
                # if LLM returned malformed output, keep original string but note issue
                response_str = json.dumps({
                    "error": "LLM output could not be parsed as JSON",
                    "raw_output": response_str
                })

            # Update analysis with result and completed status
            with get_db_session() as db_update:
                analysis_record = db_update.query(Analysis).filter(Analysis.id == analysis_id).first()
                if analysis_record:
                    analysis_record.analysis_result = response_str
                    analysis_record.status = "completed"
                    db_update.commit()

            # Save analysis results to outputs folder
            output_file = save_analysis_results(
                analysis_result=response_str,
                query=query,
                file_name=file.filename
            )
            
            return {
                "status": "success",
                "analysis_id": analysis_id,
                "query": query,
                "analysis": response_str,
                "file_processed": file.filename,
                "output_file": output_file,
                "output_message": f"Analysis saved to: {output_file}"
            }
            
        except HTTPException:
            # Update analysis with failed status
            with get_db_session() as db_error:
                analysis_record = db_error.query(Analysis).filter(Analysis.id == analysis_id).first()
                if analysis_record:
                    analysis_record.status = "failed"
                    db_error.commit()
            # propagate validation errors
            raise
        except Exception as e:
            # Update analysis with failed status
            with get_db_session() as db_error:
                analysis_record = db_error.query(Analysis).filter(Analysis.id == analysis_id).first()
                if analysis_record:
                    analysis_record.status = "failed"
                    db_error.commit()
            raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")
        
        finally:
            # Clean up uploaded file
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except:
                    pass  # Ignore cleanup errors

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)