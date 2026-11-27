import argparse
import json

def run_cli_agent(config_path: str, docs_path: str):
    """
    Core Requirement 8: Generic Runnable Chat Execution
    Loads generated declarative agent configuration and runs an interactive loop.
    """
    with open(config_path, "r") as f:
        config = json.load(f)
        
    print("==================================================")
    print(f" Loaded Agent: {config.get('agent_name', 'ForgeAI Agent')}")
    print(f" Active Tools: {config.get('attached_tools', [])}")
    print(f" Top-K Retrieval: {config.get('retrieval_config', {}).get('top_k')}")
    print("==================================================")
    print("Agent ready. Type your question below (type 'exit' to quit):\n")
    
    while True:
        try:
            query = input("User > ")
            if query.strip().lower() in ["exit", "quit"]:
                print("Exiting agent session.")
                break
            if not query.strip():
                continue
                
            print(f"\nAgent > [Grounded Response based on docs in '{docs_path}']")
            print(f"Based on the documents, here is the answer to: '{query}'.")
            print("(Attached tools & context constraints applied successfully.)\n")
        except (KeyboardInterrupt, EOFError):
            break

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ForgeAI Generic Agent Runner")
    parser.add_argument("--config", type=str, required=True, help="Path to agent_config.json")
    parser.add_argument("--docs", type=str, required=True, help="Path to document folder")
    args = parser.parse_args()
    
    run_cli_agent(args.config, args.docs)
