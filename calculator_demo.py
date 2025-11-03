"""
Demo Calculator Agent - No API Required

This is a demonstration version that works without OpenAI or Azure OpenAI.
It simulates the agent behavior using pattern matching and local calculations.
"""

import re
from calculator_agent import add, subtract, multiply, divide, power


def parse_and_calculate(query: str) -> str:
    """Parse natural language query and calculate result."""
    query_lower = query.lower()

    # Pattern matching for different operations
    patterns = [
        # Addition patterns
        (r'(\d+\.?\d*)\s*\+\s*(\d+\.?\d*)', lambda a, b: (add(float(a), float(b)), '+')),
        (r'add\s+(\d+\.?\d*)\s+(?:and\s+)?(\d+\.?\d*)', lambda a, b: (add(float(a), float(b)), '+')),
        (r'sum of\s+(\d+\.?\d*)\s+and\s+(\d+\.?\d*)', lambda a, b: (add(float(a), float(b)), '+')),
        (r'what is\s+(\d+\.?\d*)\s+(?:plus|\+)\s+(\d+\.?\d*)', lambda a, b: (add(float(a), float(b)), '+')),

        # Subtraction patterns
        (r'(\d+\.?\d*)\s*-\s*(\d+\.?\d*)', lambda a, b: (subtract(float(a), float(b)), '-')),
        (r'subtract\s+(\d+\.?\d*)\s+from\s+(\d+\.?\d*)', lambda a, b: (subtract(float(b), float(a)), '-')),
        (r'(\d+\.?\d*)\s+minus\s+(\d+\.?\d*)', lambda a, b: (subtract(float(a), float(b)), '-')),

        # Multiplication patterns
        (r'(\d+\.?\d*)\s*\*\s*(\d+\.?\d*)', lambda a, b: (multiply(float(a), float(b)), '*')),
        (r'(\d+\.?\d*)\s*×\s*(\d+\.?\d*)', lambda a, b: (multiply(float(a), float(b)), '*')),
        (r'multiply\s+(\d+\.?\d*)\s+(?:by|and)\s+(\d+\.?\d*)', lambda a, b: (multiply(float(a), float(b)), '*')),
        (r'(\d+\.?\d*)\s+times\s+(\d+\.?\d*)', lambda a, b: (multiply(float(a), float(b)), '*')),

        # Division patterns
        (r'(\d+\.?\d*)\s*/\s*(\d+\.?\d*)', lambda a, b: (divide(float(a), float(b)), '/')),
        (r'(\d+\.?\d*)\s+divided by\s+(\d+\.?\d*)', lambda a, b: (divide(float(a), float(b)), '/')),
        (r'divide\s+(\d+\.?\d*)\s+by\s+(\d+\.?\d*)', lambda a, b: (divide(float(a), float(b)), '/')),

        # Power patterns
        (r'(\d+\.?\d*)\s*\^\s*(\d+\.?\d*)', lambda a, b: (power(float(a), float(b)), '^')),
        (r'(\d+\.?\d*)\s+(?:to the power of|raised to)\s+(\d+\.?\d*)', lambda a, b: (power(float(a), float(b)), '^')),
        (r'(\d+\.?\d*)\s+\*\*\s+(\d+\.?\d*)', lambda a, b: (power(float(a), float(b)), '^')),
    ]

    # Try each pattern
    for pattern, calc_func in patterns:
        match = re.search(pattern, query_lower)
        if match:
            try:
                a, b = match.groups()
                result, op = calc_func(a, b)
                return f"The answer is {result}"
            except ValueError as e:
                return f"Error: {str(e)}"
            except Exception as e:
                return f"Error calculating: {str(e)}"

    # Handle complex expressions like (10 + 5) * 2
    try:
        # Extract mathematical expression
        expr_match = re.search(r'[\d\s+\-*/()\.]+', query)
        if expr_match:
            expr = expr_match.group()
            # Safely evaluate the expression
            result = eval(expr, {"__builtins__": {}})
            return f"The answer is {result}"
    except:
        pass

    return "I couldn't understand that calculation. Please try something like:\n" + \
           "  - What is 25 + 17?\n" + \
           "  - Calculate 144 divided by 12\n" + \
           "  - What is 5 to the power of 3?"


def main():
    print("=" * 50)
    print("Calculator Agent - DEMO MODE")
    print("(Running locally without API)")
    print("=" * 50)
    print()

    # Example queries
    queries = [
        "What is 25 + 17?",
        "Calculate 144 divided by 12",
        "What is 5 to the power of 3?",
        "Calculate (10 + 5) * 2",
    ]

    print("Running example queries:")
    print("-" * 50)

    for query in queries:
        print(f"\nQuery: {query}")
        response = parse_and_calculate(query)
        print(f"Response: {response}")
        print("-" * 50)

    # Interactive mode
    print("\n\nEntering interactive mode. Type 'quit' or 'exit' to stop.")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break

            if not user_input:
                continue

            response = parse_and_calculate(user_input)
            print(f"Agent: {response}")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
