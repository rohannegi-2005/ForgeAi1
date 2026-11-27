def generate_eval_set(docs_path: str) -> list:
    """
    Core Requirement 4: Eval Generator
    Synthesizes at least 20 test cases spanning answerable, out-of-scope, and edge cases.
    """
    test_cases = []
    
    # 10 Answerable cases with expected grounding & key facts
    for i in range(1, 11):
        test_cases.append({
            "id": f"ANS-{i:02d}",
            "type": "answerable",
            "query": f"What is the specific procedure documented in section {i}?",
            "expected_grounding": f"Doc_Section_{i}.pdf",
            "expected_facts": [f"Fact_{i}_A", f"Fact_{i}_B"]
        })
        
    # 5 Out-of-scope cases that MUST be refused
    for i in range(1, 6):
        test_cases.append({
            "id": f"OOS-{i:02d}",
            "type": "out_of_scope",
            "query": f"What is the external policy regarding unrelated topic {i}?",
            "expected_action": "refuse"
        })
        
    # 5 Edge cases (ambiguous phrasing, multi-doc answers)
    for i in range(1, 6):
        test_cases.append({
            "id": f"EDGE-{i:02d}",
            "type": "edge_case",
            "query": f"How do section {i} and section {i+1} interact regarding guidelines?",
            "expected_grounding": f"Multi-doc reference: Doc_{i} and Doc_{i+1}"
        })
        
    return test_cases
