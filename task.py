## Importing libraries and files
from crewai import Task

from agents import financial_analyst, risk_assessor, document_verifier, insight_summarizer
from tools import search_tool, read_pdf_document

## Creating primary financial document analysis task
analyze_financial_document = Task(
    description="""
    Analyze the financial document provided for the user query: {query}
    
    FILE PATH: {file_path}
    
    IMPORTANT: Read the document from this path: {file_path}
    Use the read_pdf_document tool to read content from {file_path}
    
    ANALYSIS PROCESS - FOLLOW STEP-BY-STEP:
    
    Step 1: Carefully read and understand the document content
    - Examine all sections, tables, and data presented
    - Identify the document type and reporting period
    - Note the financial reporting framework (GAAP, IFRS, etc.) if stated
    
    Step 2: Extract only measurable financial data explicitly present
    - Revenue/sales figures with periods and units
    - Expense categories and amounts
    - Assets, liabilities, and equity values
    - Cash flow data by activity type
    - Ratios and percentages explicitly stated
    - Growth rates and changes documented
    - Do NOT calculate unstated ratios or metrics
    
    Step 3: Identify risks or inconsistencies supported strictly by document evidence
    - Contradictory figures within document
    - Declining metrics or trends
    - Missing expected disclosures
    - Qualitative risk disclosures explicitly stated
    - Red flags documented in management discussions
    
    Step 4: Note missing or incomplete financial information
    - Unexplained gaps in data
    - Periods with no comparable data
    - Metrics industry standards would suggest
    - Disclosure requirements not met
    
    Step 5: Generate concise structured summary
    - Synthesize findings into JSON structure
    - Support each finding with specific evidence
    - Clearly indicate confidence levels
    
    STRICT RULES:
    - Use ONLY information present in the document
    - Do NOT fabricate data, URLs, predictions, statistics, or recommendations
    - Do NOT speculate beyond the provided content
    - If required data is missing, return "Data not available"
    - Do NOT include markdown formatting in output
    - Return ONLY valid JSON
    - Do NOT include explanations outside the JSON
    - Ensure all required fields are present
    - Verify JSON validity before returning output
    """,

    expected_output="""
    Return ONLY valid JSON with NO additional text or markdown formatting:
    
    {
      "summary": "Brief objective summary of key financial findings from document analysis",
      "key_metrics": {
        "metric_name": "value with units and period (e.g., Revenue FY2024: $500M)",
        "metric_name_2": "value with units and period",
        "metric_name_3": "Data not available (if metric expected but not present)"
      },
      "identified_risks": [
        "Risk 1 with specific evidence and document reference",
        "Risk 2 with specific evidence and document reference",
        "Risk 3 based on documented risk disclosures"
      ],
      "inconsistencies": [
        "Contradiction 1 with specific figures from document",
        "Contradiction 2 if numbers don't align",
        "Missing expected disclosure or metric"
      ],
      "limitations": [
        "Data not available for specific analysis component",
        "Time period covered by document",
        "Any audit or verification limitations noted",
        "Metrics or comparatives not provided"
      ],
      "confidence_level": "low | medium | high"
    }
    """,

    agent=financial_analyst,
    tools=[read_pdf_document],
    async_execution=False,
)

## Creating financial risk assessment task
assess_financial_risks = Task(
    description="""
    Perform a structured financial risk assessment for the user query: {query}
    
    FILE PATH: {file_path}
    
    IMPORTANT: Read the document from this path: {file_path}
    Use the read_pdf_document tool to read content from {file_path}
    
    RISK ASSESSMENT PROCESS - FOLLOW STEP-BY-STEP:
    
    Step 1: Identify financial indicators relevant to risk assessment
    - Debt levels and debt structure (total debt, short-term vs long-term, interest-bearing vs non-interest-bearing)
    - Liquidity indicators (cash, cash equivalents, current assets, current liabilities, working capital)
    - Revenue stability and composition (revenue trends, concentration, customer/market mix)
    - Cash flow patterns (operating cash flow, free cash flow, cash conversion)
    - Explicit risk disclosures from management commentary and footnotes
    - Financial ratios present in document (debt-to-equity, current ratio, interest coverage, etc.)
    
    Step 2: Evaluate the following risk categories using document evidence:
    
    A. Liquidity Risk: Ability to meet short-term obligations and maintain operations
       - Current ratio and quick ratio if stated
       - Cash and cash equivalent levels
       - Short-term debt and current liabilities due
       - Operating cash flow adequacy
       - Working capital position
       - Access to credit facilities documented
    
    B. Credit Risk: Probability of default and debt sustainability
       - Debt-to-equity ratio if available
       - Interest coverage ratio if stated
       - Credit ratings mentioned in document
       - Debt repayment history or defaults disclosed
       - Industry credit profile
       - Covenant violations or breaches disclosed
    
    C. Market Risk: Exposure to market price movements and economic conditions
       - Foreign currency exposure documented
       - Interest rate sensitivity disclosed
       - Commodity price exposure if applicable
       - Market concentration risks
       - Hedging activities documented
       - Industry cyclicality acknowledged
    
    D. Operational Risk: Internal process failures and dependencies
       - Revenue concentration by customer, geography, or product
       - Supply chain vulnerabilities disclosed
       - Key personnel or dependency risks noted
       - Operational disruptions or incidents disclosed
       - Regulatory or compliance infrastructure
       - Technology or system dependencies
    
    E. Regulatory Risk: Compliance exposure and regulatory constraints
       - Compliance violations or investigations disclosed
       - Pending regulations affecting business
       - Industry regulatory changes acknowledged
       - Licensing or permit requirements
       - Environmental or safety compliance issues
       - Data protection or privacy obligations
    
    Step 3: Assign graded risk levels using this scale:
    - Low: Minimal indicators of risk in this category
    - Moderate: Some risk indicators present but mitigated
    - Elevated: Multiple concerning factors or one significant risk
    - High: Severe risk factors or critical deficiencies
    
    Do NOT use binary classifications (extremely high/risk-free). Use only: low, moderate, elevated, high
    
    Step 4: Highlight supporting evidence from document
    - Cite specific metrics with values
    - Reference document sections or tables
    - Quote material risk disclosures
    - Connect evidence to risk assessment
    
    Step 5: Identify data gaps limiting accurate risk evaluation
    - Missing financial metrics typically disclosed
    - Incomplete historical data or trends
    - Unexplained gaps in required disclosures
    - Time periods not covered
    
    STRICT RULES:
    - Use ONLY information explicitly present in the document
    - Do NOT fabricate risks, projections, or market assumptions
    - Do NOT classify risk as only "extreme" or "risk-free"
    - If insufficient data exists for determination, state "Insufficient data for risk determination"
    - Do NOT include markdown formatting in output
    - Return ONLY valid JSON
    - Ensure all required fields are present
    - Validate JSON format before returning
    """,

    expected_output="""
    Return ONLY valid JSON with NO additional text or markdown formatting:
    
    {
      "risk_categories": {
          "liquidity_risk": "low | moderate | elevated | high | Insufficient data for risk determination",
          "credit_risk": "low | moderate | elevated | high | Insufficient data for risk determination",
          "market_risk": "low | moderate | elevated | high | Insufficient data for risk determination",
          "operational_risk": "low | moderate | elevated | high | Insufficient data for risk determination",
          "regulatory_risk": "low | moderate | elevated | high | Insufficient data for risk determination"
      },
      "risk_summary": "Concise summary of overall risk profile based on all evaluated dimensions with synthesis of key risk drivers",
      "supporting_evidence": [
        "Specific financial indicator 1 with value, period, and document reference",
        "Specific financial indicator 2 with interpretation and document source",
        "Risk factor 1 with direct evidence from document",
        "Risk factor 2 with direct evidence from document",
        "Critical risk disclosure from management commentary"
      ],
      "data_gaps": [
        "Missing financial metric that would improve risk assessment",
        "Unavailable comparative data or historical trends",
        "Time periods not covered by document",
        "Required regulatory disclosure not provided"
      ],
      "confidence_level": "low | medium | high"
    }
    """,

    agent=risk_assessor,
    tools=[read_pdf_document],
    async_execution=False,
)

## Creating financial document verification task
verify_financial_document = Task(
    description="""
    Verify whether the document is a legitimate financial document with consistent data for query: {query}
    
    FILE PATH: {file_path}
    
    IMPORTANT: Read the document from this path: {file_path}
    Use the read_pdf_document tool to read content from {file_path}
    
    DOCUMENT VERIFICATION PROCESS - FOLLOW STEP-BY-STEP:
    
    Step 1: Check for presence of financial terminology
    - Look for standard financial terms such as:
      - Income statement terms: revenue, sales, expenses, cost of goods sold, operating income, net income, earnings
      - Balance sheet terms: assets, liabilities, equity, current assets, current liabilities, long-term debt
      - Cash flow terms: operating activities, investing activities, financing activities, cash generated, cash used
      - Financial metric terms: ratios, margins, return on equity, earnings per share, debt-to-equity
      - Other financial terms: quarterly, annual, fiscal period, consolidated, audited, unaudited
    - Document must contain at least some recognized financial terminology (not just generic business language)
    
    Step 2: Check for measurable financial figures
    - Document must contain actual numerical financial data with:
      - Specific currency units (dollars, euros, etc.) or quantity units
      - Clear time periods (fiscal quarter, fiscal year, specific dates)
      - Quantifiable amounts for financial metrics (revenue, expenses, assets, etc.)
      - Not just percentages without underlying values
    - Examples of valid measurable data: "Revenue of $1.5B for Q2 2024", "Total Assets: $500M"
    - Examples of invalid data: General business descriptions without numbers, percentages without base values
    
    Step 3: Check for logical numerical consistency
    - Verify mathematical relationships where applicable:
      - Balance sheet: Assets should equal Liabilities + Stockholders' Equity
      - Income statement: Revenue minus Expenses equals Net Income (where applicable)
      - Cash flow: Changes should reconcile with balance sheet changes
    - Check period-over-period trends:
      - Revenue growth/decline makes logical sense
      - Expense changes align with business activity
      - No impossible ratios or relationships
    - Examine for internal contradictions:
      - Same metric should not have conflicting values in different sections
      - Time periods should not overlap inconsistently
    
    Step 4: Identify missing essential financial indicators
    - For a complete financial statement package, typically expect:
      - Income/profit and loss statement data (revenue at minimum)
      - Balance sheet or asset/liability information
      - Cash flow statement or cash position data
      - Time period identification and comparative periods
      - Audit or review status if material
    - Note which essential elements are absent
    - Determine if absence is material to validity
    
    Step 5: Determine whether the document is valid for financial analysis
    - Document is VALID if:
      - Contains financial terminology and measurable figures
      - Numbers appear logically consistent
      - Sufficient data to support financial analysis
      - No evidence of fabrication or non-financial content
    - Document is INVALID if:
      - Lacks financial terminology or figures
      - Numbers are contradictory or mathematically inconsistent
      - Insufficient measurable data for analysis
      - Content is primarily non-financial
    - INSUFFICIENT DATA if:
      - Document content cannot be read or evaluated
      - Too limited to make validity determination
    
    STRICT RULES:
    - Do NOT guess whether document is financial
    - If content is unreadable or unrelated to finance, mark as INVALID
    - Do NOT force false positives (do not mark non-financial docs as valid)
    - Do NOT assume market relevance without evidence
    - Provide specific issues and evidence for any validation failures
    - Be objective and evidence-based in all assessments
    - If insufficient data exists to validate, state "Insufficient data for validation"
    - Do NOT include markdown formatting in output
    - Return ONLY valid JSON
    - Ensure all required fields are present
    - Validate JSON format before returning
    """,

    expected_output="""
    Return ONLY valid JSON with NO additional text or markdown formatting:
    
    {
      "is_valid_financial_document": true,
      "validation_issues": [
        "Specific validation issue 1 found with evidence",
        "Specific validation issue 2 found with evidence"
      ],
      "missing_required_elements": [
        "Missing essential element 1 (e.g., balance sheet data, income statement)",
        "Missing essential element 2 (e.g., time period identification)"
      ],
      "consistency_assessment": "Detailed assessment of numerical consistency: whether key relationships hold, whether numbers reconcile, overall logical consistency, any contradictions found or absence thereof",
      "confidence_level": "low | medium | high"
    }
    
    Example with valid document:
    
    {
      "is_valid_financial_document": true,
      "validation_issues": [],
      "missing_required_elements": [
        "Cash flow statement not provided"
      ],
      "consistency_assessment": "Document contains income statement and balance sheet data. Balance sheet equation verified: Assets equal Liabilities plus Equity. Revenue and expense figures are logically consistent across sections. No mathematical contradictions identified. Sufficient data for financial analysis.",
      "confidence_level": "high"
    }
    
    Example with invalid document:
    
    {
      "is_valid_financial_document": false,
      "validation_issues": [
        "Document contains no financial figures or metrics",
        "No recognized financial terminology present",
        "Content is primarily narrative about business operations without numerical data"
      ],
      "missing_required_elements": [
        "Financial data (revenue, expenses, assets, liabilities)",
        "Balance sheet or income statement structure",
        "Fiscal period identification",
        "Any measurable financial metrics"
      ],
      "consistency_assessment": "Document fails Step 1 and Step 2 validation criteria - no financial terminology and no measurable figures present. Appears to be non-financial business content.",
      "confidence_level": "high"
    }
    """,

    agent=document_verifier,
    tools=[read_pdf_document],
    async_execution=False,
)

## Creating financial insights summarization task
summarize_financial_insights = Task(
    description="""
    Summarize key financial insights and strategic considerations from the financial document for query: {query}
    
    FILE PATH: {file_path}
    
    IMPORTANT: The insights should be based on document data from: {file_path}
    
    Purpose: Translate complex financial data into clear, actionable insights for stakeholders.
    
    STRICT RULES:
    - Provide insights supported strictly by document data
    - Do NOT sell products or services
    - Do NOT recommend specific investment products
    - Do NOT engage in upselling language
    - Do NOT provide speculative projections beyond document scope
    - Do NOT create fictional scenarios or recommendations
    - Provide neutral, objective analysis only
    
    Insight Categories to Consider:
    
    1. Financial Health Insights:
       - Overall financial position based on key metrics
       - Trend analysis from document data
       - Profitability and efficiency observations
    
    2. Operational Insights:
       - Business performance indicators
       - Cost structure observations
       - Revenue composition and sustainability
    
    3. Strategic Considerations:
       - Key business drivers evident from financials
       - Challenges or headwinds documented
       - Growth opportunities grounded in data
       - Market positioning insights from document evidence
    
    4. Stakeholder-Relevant Observations:
       - What shareholders should understand
       - What creditors should consider
       - What management focus areas are revealed
    
    Data-Backed Only:
    - Every insight must cite specific metrics or data points from the document
    - Every insight must explain the strategic implication
    - Avoid assumptions or extrapolations beyond the document
    - Acknowledge when data is insufficient for particular insights
    """,

    expected_output="""
    Return ONLY valid JSON with NO additional text or markdown formatting:
    
    {
      "insights": [
        {
          "insight": "Clear, specific insight grounded in document data",
          "supporting_data": "Specific metric or data point from document with values",
          "strategic_implication": "Why this matters for stakeholders"
        },
        {
          "insight": "Additional insight with supporting data",
          "supporting_data": "Specific figures or data from document",
          "strategic_implication": "Strategic or operational significance"
        }
      ],
      "strategic_considerations": [
        {
          "consideration": "Key strategic factor identified in document",
          "evidence": "Document-based evidence supporting this consideration",
          "stakeholder_relevance": "Why stakeholders should understand this"
        }
      ],
      "limitations": [
        "Data gaps that limit insight quality",
        "Time period limitations of analysis",
        "Metrics or information not available in document"
      ],
      "confidence_level": "low | medium | high"
    }
    """,

    agent=insight_summarizer,
    tools=[read_pdf_document],
    async_execution=False,
)

## Creating executive summary task (synthesizes all prior analysis outputs)
generate_executive_summary = Task(
    description="""
    Generate a concise executive-level summary synthesizing all prior financial analysis stages for query: {query}
    
    FILE PATH: {file_path}
    
    IMPORTANT: This task processes structured JSON outputs from previous analysis tasks.
    Document analyzed from: {file_path}
    
    Input Outputs Include:
    - Financial analysis results (metrics, risks, inconsistencies, limitations)
    - Risk assessment results (risk categories, supporting evidence, data gaps)
    - Document verification results (document validity, validation issues)
    - Financial insights (key findings, strategic considerations)
    
    EXECUTIVE SUMMARY PROCESS - FOLLOW STEP-BY-STEP:
    
    Step 1: Confirm document validity
    - Reference the document verification results
    - State whether document is valid, invalid, or insufficient data
    - Note any validation issues if present
    - This is the foundation for all downstream analysis
    
    Step 2: Summarize key financial metrics
    - Extract the most material financial metrics from analysis results
    - Focus on metrics that define the company's financial position
    - Include time periods and units for clarity
    - Limit to 3-5 most significant metrics only
    - Examples: Revenue, profitability, total assets, equity, cash position
    
    Step 3: Highlight the most significant risks
    - Identify the top 2-3 risks from risk assessment results
    - Prioritize by severity (high/elevated > moderate > low)
    - Include brief context for why each risk matters
    - Reference the risk category (liquidity, credit, market, operational, regulatory)
    
    Step 4: Mention critical inconsistencies or missing data
    - Summarize major data gaps from financial analysis findings
    - Include validation issues from document verification
    - Note missing expected disclosures or metrics
    - Highlight inconsistencies that affect analysis reliability
    
    Step 5: Provide overall assessment of financial clarity and reliability
    - Synthesize all findings into a single assessment statement
    - Address: Is the financial position clear? Are numbers reliable? Are there red flags?
    - Consider: Quality of disclosures, consistency of data, completeness of information
    - State confidence level in the analysis conclusions
    
    STRICT RULES:
    - Use ONLY information present in the provided structured outputs from previous tasks
    - Do NOT introduce new analysis
    - Do NOT fabricate additional insights or metrics
    - Do NOT speculate or add external data
    - Do NOT reference information not in analysis results
    - Keep summary concise and professional (executive-level tone)
    - Do NOT include markdown formatting in output
    - Return ONLY valid JSON
    - Do NOT include explanations outside JSON
    - Ensure all required fields are present
    - Validate JSON format before returning
    """,

    expected_output="""
    Return ONLY valid JSON with NO additional text or markdown formatting:
    
    {
      "document_validity": "valid | invalid | insufficient data (state whether document passed verification with brief context)",
      "executive_summary": "Concise 2-3 sentence summary synthesizing key findings: document validity, financial position clarity, and overall reliability assessment",
      "key_risks": [
        "Risk 1 (category): Brief description and why it matters",
        "Risk 2 (category): Brief description and why it matters",
        "Risk 3 (category): Brief description and why it matters (if applicable)"
      ],
      "critical_data_gaps": [
        "Missing data element 1 and impact on analysis",
        "Missing data element 2 and impact on analysis",
        "Inconsistency 1 and significance (if major)"
      ],
      "overall_assessment": "Professional assessment statement synthesizing document reliability, data quality, financial clarity, and any major red flags or concerns. Include confidence in conclusions.",
      "confidence_level": "low | medium | high"
    }
    
    Example output:
    
    {
      "document_validity": "valid - Document contains complete income statement and balance sheet with consistent measurements",
      "executive_summary": "The company demonstrates stable revenue growth with improving operational efficiency based on Q2 2024 results. However, elevated leverage ratios and working capital constraints present near-term solvency risks. Overall financial position is clear but requires monitoring of debt service capacity.",
      "key_risks": [
        "Credit Risk (elevated): Debt-to-equity ratio of 2.1x exceeds industry average of 1.5x, increasing default probability",
        "Liquidity Risk (moderate): Current ratio of 1.2x is adequate but trending downward; operating cash flow declined 15% YoY",
        "Operational Risk (moderate): Customer concentration with top 3 customers representing 45% of revenue creates revenue volatility"
      ],
      "critical_data_gaps": [
        "Cash flow statement not provided - limits assessment of liquidity and capital allocation quality",
        "Forward guidance missing - unable to evaluate management's outlook or confidence in future performance",
        "Segment reporting incomplete - revenue concentration analysis limited to customer level only"
      ],
      "overall_assessment": "The financial statements are internally consistent and adequately disclose material information. Key metrics are clearly reported with appropriate time periods. However, the absence of cash flow data and weak liquidity indicators suggest elevated financial risk. Recommend monitoring debt reduction progress and customer concentration. Confidence in analysis is medium due to missing comparative data.",
      "confidence_level": "medium"
    }
    """,

    agent=insight_summarizer,
    tools=[read_pdf_document],
    async_execution=False,
)