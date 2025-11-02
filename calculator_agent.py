"""
Basic Calculator Agent using LlamaIndex

This example demonstrates how to create a simple agent that can perform
basic mathematical operations using LlamaIndex's ReActAgent.
Supports both OpenAI and Azure OpenAI.
"""

import os
import sys
import asyncio
from llama_index.core.agent import ReActAgent
from llama_index.core.tools import FunctionTool
from llama_index.llms.openai import OpenAI

try:
    from llama_index.llms.azure_openai import AzureOpenAI
    AZURE_AVAILABLE = True
except ImportError:
    AZURE_AVAILABLE = False


def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    """Raise a to the power of b."""
    return a ** b


async def run_query(agent, query):
    """Run a single query through the agent."""
    print(f"\nQuery: {query}")
    handler = agent.run(user_msg=query)
    result = await handler
    print(f"Response: {result}")
    print("-" * 50)
    return result


async def interactive_mode(agent):
    """Run the agent in interactive mode."""
    print("\n\nEntering interactive mode. Type 'quit' or 'exit' to stop.")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break

        if not user_input:
            continue

        try:
            handler = agent.run(user_msg=user_input)
            response = await handler
            print(f"Agent: {response}")
        except Exception as e:
            print(f"Error: {e}")


async def main():
    # Check if using Azure OpenAI
    use_azure = os.getenv("USE_AZURE_OPENAI", "").lower() in ["true", "1", "yes"]

    if use_azure:
        # Azure OpenAI configuration
        if not AZURE_AVAILABLE:
            print("ERROR: Azure OpenAI support not installed!")
            print("\nPlease install the Azure OpenAI package:")
            print("  pip install llama-index-llms-azure-openai")
            sys.exit(1)

        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
        azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
        azure_api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

        if not azure_endpoint or not azure_api_key or not azure_deployment:
            print("ERROR: Azure OpenAI configuration incomplete!")
            print("\nRequired environment variables:")
            print("  - AZURE_OPENAI_ENDPOINT (e.g., https://your-resource.openai.azure.com/)")
            print("  - AZURE_OPENAI_API_KEY")
            print("  - AZURE_OPENAI_DEPLOYMENT (your deployment name)")
            print("\nOptional:")
            print("  - AZURE_OPENAI_API_VERSION (default: 2024-02-15-preview)")
            sys.exit(1)

        print(f"Using Azure OpenAI - Endpoint: {azure_endpoint}")
        print(f"Deployment: {azure_deployment}")

        # Initialize Azure OpenAI LLM
        llm = AzureOpenAI(
            model=azure_deployment,
            deployment_name=azure_deployment,
            api_key=azure_api_key,
            azure_endpoint=azure_endpoint,
            api_version=azure_api_version,
            temperature=0,
        )
    else:
        # Standard OpenAI configuration
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("ERROR: OPENAI_API_KEY environment variable is not set!")
            print("\nTo use this calculator agent, you need to set your OpenAI API key:")
            print("  export OPENAI_API_KEY='your-api-key-here'")
            print("\nOr to use Azure OpenAI:")
            print("  export USE_AZURE_OPENAI=true")
            print("  export AZURE_OPENAI_ENDPOINT='https://your-resource.openai.azure.com/'")
            print("  export AZURE_OPENAI_API_KEY='your-azure-key'")
            print("  export AZURE_OPENAI_DEPLOYMENT='your-deployment-name'")
            print("\nGet your API key from: https://platform.openai.com/api-keys")
            sys.exit(1)

        # Validate API key format
        if api_key.startswith("your-") or "****" in api_key or len(api_key) < 20:
            print("ERROR: Invalid API key detected!")
            print("\nIt looks like you're using a placeholder API key.")
            print("Please replace it with your actual OpenAI API key.")
            print("\nGet your real API key from: https://platform.openai.com/api-keys")
            print("\nThen run:")
            print("  export OPENAI_API_KEY='sk-your-actual-key-here'")
            print("  ./start")
            sys.exit(1)

        print("Using OpenAI API")

        # Initialize standard OpenAI LLM
        llm = OpenAI(model="gpt-3.5-turbo", temperature=0)

    # Create function tools from the calculator functions
    add_tool = FunctionTool.from_defaults(fn=add)
    subtract_tool = FunctionTool.from_defaults(fn=subtract)
    multiply_tool = FunctionTool.from_defaults(fn=multiply)
    divide_tool = FunctionTool.from_defaults(fn=divide)
    power_tool = FunctionTool.from_defaults(fn=power)

    # Create the ReActAgent with calculator tools
    agent = ReActAgent(
        name="Calculator Agent",
        description="An agent that can perform mathematical calculations",
        tools=[add_tool, subtract_tool, multiply_tool, divide_tool, power_tool],
        llm=llm,
        verbose=True,
    )

    print("Calculator Agent initialized!")
    print("=" * 50)

    # Example queries
    queries = [
        "What is 25 + 17?",
        "Calculate 144 divided by 12",
        "What is 5 to the power of 3?",
        "Calculate (10 + 5) * 2",
    ]

    try:
        for query in queries:
            await run_query(agent, query)

        # Interactive mode
        await interactive_mode(agent)
    except Exception as e:
        error_message = str(e)
        print("\n" + "=" * 50)
        print("ERROR: Agent execution failed")
        print("=" * 50)

        if "AuthenticationError" in str(type(e)) or "401" in error_message:
            print("\nAuthentication Error: Your API key is invalid or incorrect.")
            print("\nPlease check:")
            print("  1. Your API key is correct and active")
            print("  2. Your API key starts with 'sk-'")
            print("  3. You have sufficient credits in your OpenAI account")
            print("\nGet a valid API key from: https://platform.openai.com/api-keys")
        elif "RateLimitError" in str(type(e)) or "429" in error_message:
            print("\nRate Limit Error: You've exceeded your API quota.")
            print("\nPlease check your OpenAI usage and billing at:")
            print("  https://platform.openai.com/usage")
        else:
            print(f"\nError details: {error_message}")

        print("\n" + "=" * 50)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
