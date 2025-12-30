import sys
from agent import create_story_agent

def main():
    print("--- Smart Story Visualization Agent ---")
    
    agent = create_story_agent()
    
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        user_input = input("Enter a book or story name (or a preference): ")
    
    if not user_input:
        print("No input provided. Exiting.")
        return

    print(f"\nProcessing: {user_input}...\n")
    
    try:
        # For the manual agent, we use .run()
        output = agent.run(user_input)
        print("\n--- Agent Response ---")
        print(output)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
