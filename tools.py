## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool

try:
    from crewai_tools.tools.serper_dev_tool import SerperDevTool
    search_tool = SerperDevTool()
except ImportError:
    @tool
    def search_tool(query: str) -> str:
        """Fallback search tool that returns a placeholder"""
        return f"Search results for: {query}\n(Serper tool not available)"

@tool
def read_pdf_document(path: str = 'data/sample.pdf') -> str:
    """Read and extract text from a PDF or text financial document
    
    Args:
        path: Path to the PDF or text file
        
    Returns:
        Extracted text from the document
    """
    try:
        import pdfplumber
        
        # Try to read as PDF first
        if path.endswith('.pdf') or not path.endswith('.txt'):
            try:
                text = ""
                with pdfplumber.open(path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            # Clean up multiple newlines
                            page_text = '\n'.join([line for line in page_text.split('\n') if line.strip()])
                            text += page_text + "\n"
                return text if text else f"No text found in {path}"
            except Exception as pdf_error:
                # If PDF fails, try as text file
                if path.endswith('.pdf'):
                    # This is supposed to be a PDF but failed - return error
                    return f"Error reading PDF: {str(pdf_error)}"
                # Otherwise fall through to text file handling
        
        # Try reading as text file
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        
        if text:
            # Clean up multiple newlines
            text = '\n'.join([line for line in text.split('\n') if line.strip()])
            return text
        else:
            return f"No text found in {path}"
            
    except FileNotFoundError:
        return f"File not found: {path}"
    except Exception as e:
        return f"Error reading file: {str(e)}"

# Legacy class for backwards compatibility
class FinancialDocumentTool():
    read_data_tool = read_pdf_document

## Creating Investment Analysis Tool
class InvestmentTool:
    async def analyze_investment_tool(financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data
        
        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1
                
        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool:
    async def create_risk_assessment_tool(financial_document_data):        
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"