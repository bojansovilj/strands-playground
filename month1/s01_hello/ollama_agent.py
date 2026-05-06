import time
from strands import Agent, tool
from strands.models.ollama import OllamaModel


# ... keep calculator tool identical ...
# ... keep calculator tool identical ...

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression. Supports +, -, *, /, **, %.

    Args:
        expression: A math expression like "1247 * 89"

    Returns:
        The result as a string.
    """
    # Safe-ish eval for arithmetic only
    allowed = set("0123456789+-*/.()% ")
    if not all(c in allowed for c in expression):
        return f"Error: invalid characters in expression"
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


def main():
    model = OllamaModel(
        host="http://localhost:11434",
        model_id="llama3.1",
    )
    agent = Agent(
        model=model,
        tools=[calculator],
        system_prompt="You are a precise math assistant. Use the calculator tool for arithmetic.",
    )

    question = "What is 1247 * 89, and is the result prime?"

    print(f"=== OLLAMA (llama3.1) ===")
    print(f"Q: {question}\n")
    t0 = time.time()
    response = agent(question)
    elapsed = time.time() - t0
    print(f"\nA: {response}")
    print(f"\n[elapsed: {elapsed:.2f}s]")


if __name__ == "__main__":
    main()