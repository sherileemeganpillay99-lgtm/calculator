# Calculator Agent with LlamaIndex - Detailed Guide

A comprehensive example of building an AI agent using LlamaIndex's ReActAgent that can perform mathematical calculations through natural language queries.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Setup](#setup)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Code Walkthrough](#code-walkthrough)
- [Advanced Concepts](#advanced-concepts)

## Overview

This project demonstrates how to build a basic agent using LlamaIndex that can:
- Understand natural language math queries
- Reason about which operations to perform
- Execute calculator functions
- Chain multiple operations together
- Provide conversational responses

**Key Technologies:**
- **LlamaIndex**: Framework for building LLM applications
- **ReActAgent**: Agent that uses Reasoning + Acting pattern
- **OpenAI GPT-3.5**: Large language model for understanding and reasoning
- **FunctionTool**: Wrapper for Python functions to make them callable by agents

## Architecture

```
User Query
    ↓
ReActAgent (LLM-powered)
    ↓
Reasoning Loop:
  1. Understand the query
  2. Decide which tool(s) to use
  3. Call tool(s) with parameters
  4. Observe results
  5. Reason about next steps
    ↓
FunctionTools (Calculator Operations)
    ↓
Result returned to user
```

### Components

1. **Calculator Functions** - Pure Python functions for math operations
2. **FunctionTools** - Wrappers that expose functions to the agent
3. **LLM (GPT-3.5)** - Brain of the agent for understanding and reasoning
4. **ReActAgent** - Orchestrates the reasoning and action loop
5. **Interactive Loop** - User interface for querying the agent

## Setup

### Prerequisites

- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. Create a virtual environment (recommended):
```bash
python3 -m venv calculator_venv
source calculator_venv/bin/activate  # On Windows: calculator_venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install llama-index llama-index-llms-openai openai
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

3. Set your OpenAI API key:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

For permanent setup, add to your shell profile (~/.bashrc, ~/.zshrc, etc.):
```bash
echo 'export OPENAI_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

## Usage

### Running the Agent

```bash
python calculator_agent.py
```

### Example Session

```
Calculator Agent initialized!
==================================================

Query: What is 25 + 17?
> Running step 1...
Thought: I need to add two numbers
Action: add
Action Input: {"a": 25, "b": 17}
Observation: 42
Response: The result of 25 + 17 is 42.
--------------------------------------------------

Query: Calculate (10 + 5) * 2
> Running step 1...
Thought: I need to first add 10 and 5, then multiply by 2
Action: add
Action Input: {"a": 10, "b": 5}
Observation: 15
> Running step 2...
Thought: Now I need to multiply 15 by 2
Action: multiply
Action Input: {"a": 15, "b": 2}
Observation: 30
Response: The result of (10 + 5) * 2 is 30.
--------------------------------------------------

Entering interactive mode. Type 'quit' or 'exit' to stop.
==================================================

You: What's 2 to the power of 8?
Agent: The result of 2 to the power of 8 is 256.

You: quit
Goodbye!
```

## How It Works

### The ReAct Pattern

ReAct stands for **Reasoning + Acting**. The agent follows this loop:

1. **Thought**: Reason about what to do next
2. **Action**: Decide which tool to call
3. **Action Input**: Determine parameters for the tool
4. **Observation**: Receive the result from the tool
5. **Repeat or Finish**: Continue until the answer is complete

### Agent Decision Process

When you ask "What is 25 + 17?", the agent:

1. **Understands** the query through the LLM
2. **Identifies** that this requires the `add` function
3. **Extracts** parameters: a=25, b=17
4. **Calls** the add tool
5. **Receives** the result: 42
6. **Formulates** a natural language response

### Multi-Step Reasoning

For complex queries like "Calculate (10 + 5) * 2":

1. Agent breaks down into steps
2. First calls `add(10, 5)` → gets 15
3. Then calls `multiply(15, 2)` → gets 30
4. Returns final answer

## Code Walkthrough

### 1. Calculator Functions ([calculator_agent.py:15-39](calculator_agent.py#L15-L39))

```python
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b
```

**Key Points:**
- Simple Python functions with type hints
- Docstrings are critical - they help the LLM understand what each function does
- Error handling (e.g., division by zero check)

### 2. Function Tools Creation ([calculator_agent.py:52-57](calculator_agent.py#L52-L57))

```python
add_tool = FunctionTool.from_defaults(fn=add)
```

**What happens here:**
- `FunctionTool.from_defaults()` wraps the Python function
- Automatically parses the function signature and docstring
- Creates a schema that the LLM can understand
- Makes the function callable by the agent

### 3. LLM Initialization ([calculator_agent.py:60](calculator_agent.py#L60))

```python
llm = OpenAI(model="gpt-3.5-turbo", temperature=0)
```

**Parameters explained:**
- `model`: Which GPT model to use (gpt-3.5-turbo is fast and cheap)
- `temperature=0`: Makes responses deterministic (always same for same input)

### 4. Agent Creation ([calculator_agent.py:63-67](calculator_agent.py#L63-L67))

```python
agent = ReActAgent.from_tools(
    [add_tool, subtract_tool, multiply_tool, divide_tool, power_tool],
    llm=llm,
    verbose=True,
)
```

**Configuration:**
- Receives list of available tools
- Uses the specified LLM for reasoning
- `verbose=True` shows the reasoning process

### 5. Agent Interaction ([calculator_agent.py:82](calculator_agent.py#L82))

```python
response = agent.chat(query)
```

**Under the hood:**
- Maintains conversation history
- Agent can reference previous calculations
- Each call goes through the full ReAct loop

## Advanced Concepts

### Why Use Agents Instead of Direct Function Calls?

**Traditional Approach:**
```python
# Hardcoded logic
if "add" in query:
    result = add(x, y)
elif "multiply" in query:
    result = multiply(x, y)
```

**Agent Approach:**
- LLM understands intent from natural language
- No need to parse queries manually
- Can handle complex, multi-step calculations
- Adapts to different phrasings of the same question

### Function Tool Schema

When you create a FunctionTool, LlamaIndex generates a schema like:

```json
{
  "name": "add",
  "description": "Add two numbers together.",
  "parameters": {
    "type": "object",
    "properties": {
      "a": {"type": "number"},
      "b": {"type": "number"}
    }
  }
}
```

This schema is sent to the LLM so it knows how to call the function.

### Agent Memory

The `agent.chat()` method maintains conversation history:

```python
response1 = agent.chat("What is 5 + 3?")  # Returns 8
response2 = agent.chat("Now multiply that by 2")  # Returns 16
```

The agent remembers "that" refers to the previous result (8).

### Error Handling

The agent handles errors gracefully:

```python
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

When the LLM tries to divide by zero, it receives the error and can explain it to the user.

### Extending the Agent

To add new capabilities:

1. **Create a new function:**
```python
def square_root(a: float) -> float:
    """Calculate the square root of a number."""
    import math
    return math.sqrt(a)
```

2. **Wrap it as a tool:**
```python
sqrt_tool = FunctionTool.from_defaults(fn=square_root)
```

3. **Add to agent's tool list:**
```python
agent = ReActAgent.from_tools(
    [add_tool, subtract_tool, multiply_tool, divide_tool, power_tool, sqrt_tool],
    llm=llm,
    verbose=True,
)
```

That's it! The agent can now use the new function.

### Cost Considerations

Each query to the agent makes API calls to OpenAI:

- **Simple query**: 1-2 API calls (~$0.0001-0.0002)
- **Complex query**: 3-5 API calls (~$0.0003-0.0005)

Using `gpt-3.5-turbo` keeps costs low. For production, consider:
- Caching common queries
- Using local models (via Ollama/LM Studio)
- Setting max iterations to prevent infinite loops

### Production Improvements

For a production calculator agent, consider:

1. **Add more operations**: trigonometry, logarithms, statistics
2. **Input validation**: ensure parameters are valid
3. **Rate limiting**: prevent API abuse
4. **Logging**: track usage and errors
5. **Web interface**: Flask/FastAPI instead of CLI
6. **Streaming responses**: show reasoning in real-time
7. **Local LLM**: Use open-source models to avoid API costs

## Troubleshooting

### "OPENAI_API_KEY not set"
Set your API key: `export OPENAI_API_KEY='sk-...'`

### "Rate limit exceeded"
You've hit OpenAI's rate limit. Wait a moment or upgrade your plan.

### "Module not found"
Activate your virtual environment: `source calculator_venv/bin/activate`

### Agent gives wrong answers
- Try increasing temperature for more creativity
- Or decrease to 0 for more deterministic results
- Check your function implementations for bugs

### Agent doesn't use the right tool
- Improve function docstrings to be more descriptive
- The LLM uses docstrings to decide which function to call

## Further Reading

- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [ReAct Paper](https://arxiv.org/abs/2210.03629)
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)
- [Building Agents with LlamaIndex](https://docs.llamaindex.ai/en/stable/understanding/agent/)

## License

This is an educational example. Feel free to use and modify for your projects.
