def generate_agent_config(requirements: dict) -> dict:
    """
    Core Requirement 3: Agent Generator & Tool Selector
    Generates declarative JSON definition with tools attached dynamically based on brief needs.
    """
    available_tools = []
    brief_lower = requirements["brief"].lower()
    
    # Attach only relevant tools from registry
    if any(k in brief_lower for k in ["price", "cost", "calculate", "math", "total"]):
        available_tools.append("calculator")
    if any(k in brief_lower for k in ["part", "catalogue", "csv", "sku", "inventory", "spares"]):
        available_tools.append("csv_lookup")
    if any(k in brief_lower for k in ["date", "today", "deadline"]):
        available_tools.append("get_current_date")
        
    return {
        "agent_name": "ForgeAI_Generated_Agent",
        "system_prompt": (
            "You are a specialized enterprise AI assistant. "
            "Answer user questions strictly based on the provided context documents. "
            "If the requested information is not present in the documents, state clearly "
            "that you do not have sufficient information to answer."
        ),
        "retrieval_config": {
            "chunk_size": 500,
            "chunk_overlap": 50,
            "top_k": 4
        },
        "attached_tools": available_tools,
        "output_contract": "Structured Markdown output with strict factual attribution."
    }
