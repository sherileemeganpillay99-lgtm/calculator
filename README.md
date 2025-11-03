# Calculator Agent with Azure OpenAI Support

A LlamaIndex-based calculator agent that performs mathematical calculations through natural language using either OpenAI or Azure OpenAI.

## Quick Start

### 🎮 Demo Mode (No API Required!)

Try the calculator agent immediately without any API keys:

```bash
./start_demo
```

This runs a local demo that simulates the AI agent behavior using pattern matching.

### For Azure OpenAI Users:

```bash
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_ENDPOINT='https://your-resource.openai.azure.com/'
export AZURE_OPENAI_API_KEY='your-azure-api-key'
export AZURE_OPENAI_DEPLOYMENT='your-deployment-name'
./start
```

**See [AZURE_SETUP.md](AZURE_SETUP.md) for detailed Azure OpenAI setup instructions.**

### For Standard OpenAI Users:

```bash
export OPENAI_API_KEY='sk-your-api-key'
./start
```

## Features

- ✅ **Demo mode** - Try it instantly without API keys!
- ✅ Natural language math queries
- ✅ Supports OpenAI and Azure OpenAI
- ✅ Basic operations: add, subtract, multiply, divide, power
- ✅ Multi-step calculations
- ✅ Interactive mode for continuous queries
- ✅ Built-in validation and error handling

## What Can It Do?

Ask questions like:
- "What is 25 + 17?"
- "Calculate 144 divided by 12"
- "What is 5 to the power of 3?"
- "Calculate (10 + 5) * 2"

## Documentation

- **[SETUP.md](SETUP.md)** - Complete setup guide for both OpenAI and Azure OpenAI
- **[AZURE_SETUP.md](AZURE_SETUP.md)** - Quick reference for Azure OpenAI configuration
- **[test_calculator.py](test_calculator.py)** - Test calculator functions without API

## Files

- `start_demo` - **Demo mode (no API needed!)**
- `start` - Main startup script with dependency management
- `calculator_agent.py` - Calculator agent implementation with AI
- `calculator_demo.py` - Demo calculator without API
- `test_calculator.py` - Standalone calculator function tests
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.8+
- Virtual environment (already set up)
- Either:
  - OpenAI API key, OR
  - Azure OpenAI subscription with deployed model

## Testing Without API

Test calculator functions locally without needing any API:

```bash
source bin/activate
python test_calculator.py
```

## Support

- **Setup Issues**: See [SETUP.md](SETUP.md)
- **Azure OpenAI**: See [AZURE_SETUP.md](AZURE_SETUP.md)
- **OpenAI API**: https://help.openai.com/
- **Azure OpenAI**: https://learn.microsoft.com/en-us/azure/ai-services/openai/
- **LlamaIndex**: https://docs.llamaindex.ai/
