import os
import argparse
import json
from engine.intake import process_intake
from engine.generator import generate_agent_config
from engine.eval_builder import generate_eval_set
from engine.judge import run_evaluations
from engine.optimizer import optimize_agent

def run_factory(brief_text: str, docs_path: str):
    print("==================================================")
    print("       FORGE AI: AUTOMATED AGENT FACTORY         ")
    print("==================================================")
    
    print("\n[1/5] Running Intake & Groundability Guard...")
    requirements = process_intake(brief_text, docs_path)
    print(f" -> Brief scope analyzed. Documents checked: {len(requirements['available_docs'])} files.")
    print(f" -> Groundable Status: {requirements['groundable']}")
    
    print("\n[2/5] Generating Declarative Agent Config & Tool Selection...")
    agent_config = generate_agent_config(requirements)
    print(f" -> Agent Config generated with tools: {agent_config['attached_tools']}")
    
    print("\n[3/5] Auto-Generating Synthetic Benchmark Evaluation Set (20+ cases)...")
    eval_set = generate_eval_set(docs_path)
    print(f" -> Created {len(eval_set)} evaluation test cases (Answerable, Out-of-Scope, Edge Cases).")
    
    print("\n[4/5] Executing Base LLM-as-a-Judge Evaluation...")
    scorecard, failures = run_evaluations(agent_config, eval_set)
    print(f" -> Base Accuracy: {scorecard['accuracy'] * 100}% ({scorecard['passed']}/{scorecard['total']} passed)")
    
    print("\n[5/5] Running Critic-Optimizer Self-Improvement Loop (Max 3 Iterations)...")
    final_config, final_report = optimize_agent(agent_config, eval_set, scorecard, failures, max_iters=3)
    
    os.makedirs("./output", exist_ok=True)
    with open("./output/agent_config.json", "w") as f:
        json.dump(final_config, f, indent=2)
        
    with open("./output/REPORT.md", "w") as f:
        f.write(final_report)
        
    print("\n==================================================")
    print("   FORGE AI EXECUTION COMPLETE - ARTIFACTS SAVED   ")
    print("==================================================")
    print("Config saved to: ./output/agent_config.json")
    print("Report saved to: ./output/REPORT.md")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ForgeAI Autonomous Agent Factory")
    parser.add_argument("--brief", type=str, required=True, help="One-paragraph brief")
    parser.add_argument("--docs", type=str, required=True, help="Path to document folder")
    args = parser.parse_args()
    
    run_factory(args.brief, args.docs)
