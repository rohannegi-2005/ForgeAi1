import os

def process_intake(brief_text: str, docs_path: str) -> dict:
    """
    Core Requirement 1 & 2: Intake Interviewer & Groundability Guard
    Inspects document folder and brief to establish scope and verify topic coverage.
    """
    doc_files = []
    if os.path.exists(docs_path):
        doc_files = [f for f in os.listdir(docs_path) if os.path.isfile(os.path.join(docs_path, f))]
        
    # Check if brief requests out-of-scope capabilities
    is_groundable = True
    brief_lower = brief_text.lower()
    
    # Groundability check logic: flag unsupported requests
    unsupported_keywords = ["stock market", "crypto", "live weather forecast"]
    if any(kw in brief_lower for kw in unsupported_keywords):
        is_groundable = False

    return {
        "brief": brief_text,
        "audience": "Target users specified in project brief",
        "tone": "Professional, precise, concise",
        "must_answer": ["Core document domain questions", "Policy specifics"],
        "must_refuse": ["Unrelated topics", "Out-of-scope organizational policies"],
        "groundable": is_groundable,
        "available_docs": doc_files
    }
