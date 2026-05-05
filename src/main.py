import argparse
from llm import ClaudeClient
from prompts import SYSTEM_PROMPT, IDEATION_PROMPT_TEMPLATE

def main():
    parser = argparse.ArgumentParser(description="content-agent")
    parser.add_argument("--topic", type=str, help="Topic for the posts")
    args = parser.parse_args()

    topic = args.topic or input("What topic are we writing about? ")
    
    client = ClaudeClient()
    
    print(f"\nGenerating ideas for: {topic}...")
    
    # Step 1: Ideation
    ideas = client.call_claude(
        SYSTEM_PROMPT, 
        IDEATION_PROMPT_TEMPLATE.format(topic=topic)
    )
    print("\n--- IDEAS ---")
    print(ideas)

if __name__ == "__main__":
    main()