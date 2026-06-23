def main():
    from .agent import AIAgent
    agent = AIAgent("demo-agent")
    result = agent.chat("Hello! What can you help me with?")
    print(f"Agent ({agent.name}): {result}")

if __name__ == "__main__":
    main()
