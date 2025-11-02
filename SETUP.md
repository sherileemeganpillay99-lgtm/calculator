# Calculator Agent Setup Guide

This is a LlamaIndex-based calculator agent that uses OpenAI or Azure OpenAI API to perform mathematical calculations through natural language.

## Prerequisites

Choose one of the following:

1. **OpenAI API Key** - Standard OpenAI API
   - Get one from: https://platform.openai.com/api-keys
   - Make sure you have credits in your account

2. **Azure OpenAI** - Azure OpenAI Service
   - Requires an Azure subscription
   - Set up Azure OpenAI resource in Azure Portal
   - Deploy a model (e.g., gpt-35-turbo or gpt-4)

## Quick Start

### Option 1: Using Standard OpenAI

#### Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (it starts with `sk-`)

#### Step 2: Set Your API Key

Choose one of these methods:

**Standard OpenAI**
```bash
export OPENAI_API_KEY='sk-your-actual-key-here'
```

**Incident AI**
```bash
export INCIDENT_AI_API_KEY='sk-your-actual-key-here'
```

**AI Insights**
```bash
export AI_INSIGHTS_API_KEY='sk-your-actual-key-here'
```

### Option 2: Using Azure OpenAI

#### Step 1: Set Up Azure OpenAI

1. Go to Azure Portal: https://portal.azure.com
2. Create an Azure OpenAI resource
3. Deploy a model (e.g., gpt-35-turbo)
4. Get your endpoint and API key from the resource

#### Step 2: Configure Azure OpenAI

Set the following environment variables:

```bash
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_ENDPOINT='https://your-resource.openai.azure.com/'
export AZURE_OPENAI_API_KEY='your-azure-api-key'
export AZURE_OPENAI_DEPLOYMENT='your-deployment-name'
```

Optional:
```bash
export AZURE_OPENAI_API_VERSION='2024-02-15-preview'
```

**Where to find these values in Azure Portal:**
- **Endpoint**: Azure OpenAI resource → Keys and Endpoint → Endpoint
- **API Key**: Azure OpenAI resource → Keys and Endpoint → Key 1 or Key 2
- **Deployment Name**: Azure OpenAI resource → Model deployments → Your deployment name

### Step 3: Run the Agent

```bash
./start
```

The script will:
1. Activate the virtual environment
2. Install dependencies
3. Test calculator functions
4. Check for a valid API key
5. Run the calculator agent with example queries
6. Enter interactive mode for custom calculations

## What the Agent Can Do

The calculator agent can:
- Add, subtract, multiply, divide numbers
- Calculate powers and exponents
- Handle complex multi-step calculations
- Understand natural language math queries

## Example Queries

Once running, you can ask questions like:
- "What is 25 + 17?"
- "Calculate 144 divided by 12"
- "What is 5 to the power of 3?"
- "Calculate (10 + 5) * 2"

## Testing Without OpenAI

To test the calculator functions without needing an API key:

```bash
source bin/activate
python test_calculator.py
```

## Troubleshooting

### General Issues

**"Invalid API key detected"**
- Make sure you're using a real API key from OpenAI
- API keys start with `sk-`
- Don't use placeholder text like `your-api-key-here`

**Network Errors**
- Check your internet connection
- Verify you can access api.openai.com (or your Azure endpoint)

### OpenAI-Specific Issues

**"Authentication Error: 401"**
- Your API key is incorrect or inactive
- Verify the key at https://platform.openai.com/api-keys

**"Rate Limit Error: 429"**
- You've exceeded your API quota
- Check usage at https://platform.openai.com/usage
- Add billing/credits to your account

### Azure OpenAI-Specific Issues

**"Azure OpenAI configuration incomplete"**
- Make sure all required environment variables are set:
  - `USE_AZURE_OPENAI=true`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_DEPLOYMENT`

**"Deployment not found"**
- Verify your deployment name matches what's in Azure Portal
- Check that the model is deployed and not in a failed state

**"API version not supported"**
- Try updating the API version:
  ```bash
  export AZURE_OPENAI_API_VERSION='2024-02-15-preview'
  ```

**"Quota exceeded"**
- Check your Azure OpenAI quota in Azure Portal
- Request a quota increase if needed

## Files

- `start` - Main startup script
- `calculator_agent.py` - The calculator agent implementation
- `test_calculator.py` - Tests for calculator functions (no API needed)
- `requirements.txt` - Python dependencies

## Support

For issues with:
- **This calculator agent**: Check the error messages in the terminal
- **OpenAI API**: Visit https://help.openai.com/
- **Azure OpenAI**: Visit https://learn.microsoft.com/en-us/azure/ai-services/openai/
- **LlamaIndex**: Visit https://docs.llamaindex.ai/
