#!/usr/bin/env python3
"""
Example usage of the Educational AI Agent
This script demonstrates how to use the EducationalAIAgent class programmatically.
"""

from explanation import EducationalAIAgent
import os

def main():
    """
    Example usage of the Educational AI Agent
    """
    print("🎓 Educational AI Agent - Example Usage")
    print("=" * 50)
    
    try:
        # Initialize the agent
        # You can pass the API key directly or use environment variables
        agent = EducationalAIAgent()
        
        # Example topics to explain
        topics = [
            "What is artificial intelligence?",
            "How does the internet work?",
            "Explain photosynthesis in simple terms",
            "What are black holes?",
            "How do vaccines work?"
        ]
        
        print("Getting explanations for sample topics...\n")
        
        for i, topic in enumerate(topics, 1):
            print(f"📝 Topic {i}: {topic}")
            print("-" * 40)
            
            # Get explanation
            explanation = agent.get_explanation(topic)
            
            # Print first 200 characters of the explanation
            preview = explanation[:200] + "..." if len(explanation) > 200 else explanation
            print(f"📚 {preview}\n")
            
            # Ask if user wants to see the full explanation
            if len(explanation) > 200:
                show_full = input("Would you like to see the full explanation? (y/n): ").lower()
                if show_full == 'y':
                    print(f"\n📚 Full explanation:\n{explanation}\n")
            
            # Ask if user wants to continue
            if i < len(topics):
                continue_demo = input("Continue to next topic? (y/n): ").lower()
                if continue_demo != 'y':
                    break
            print()
        
        # Demonstrate conversation history
        print("\n" + "=" * 50)
        print("💾 Conversation History Management")
        print("=" * 50)
        
        # Save conversation
        print("Saving conversation to 'demo_conversation.json'...")
        agent.save_conversation("demo_conversation.json")
        
        # Clear history
        print("Clearing conversation history...")
        agent.clear_history()
        
        # Load conversation back
        print("Loading conversation from 'demo_conversation.json'...")
        agent.load_conversation("demo_conversation.json")
        
        print("\n✅ Demo completed successfully!")
        print("You can now run 'python explanation.py' for interactive mode.")
        
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        print("\nTo fix this:")
        print("1. Get an OpenAI API key from https://platform.openai.com/api-keys")
        print("2. Set it as an environment variable:")
        print("   Windows: set OPENAI_API_KEY=your_api_key_here")
        print("   Linux/Mac: export OPENAI_API_KEY=your_api_key_here")
        print("3. Or create a .env file with OPENAI_API_KEY=your_api_key_here")
        
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

if __name__ == "__main__":
    main()
