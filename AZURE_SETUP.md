# Azure OpenAI Quick Setup Guide

This guide will help you set up the calculator agent to use Azure OpenAI.

## Step 1: Get Your Azure OpenAI Credentials

### From Azure Portal:

1. Go to https://portal.azure.com
2. Navigate to your Azure OpenAI resource
3. Click on **"Keys and Endpoint"** in the left menu

You'll need:
- **Endpoint**: Copy the endpoint URL (e.g., `https://your-resource.openai.azure.com/`)
- **API Key**: Copy Key 1 or Key 2

4. Navigate to **"Model deployments"**
5. Note your deployment name (e.g., `gpt-35-turbo`)

## Step 2: Set Environment Variables

Copy and paste these commands, replacing the values with your actual credentials:

```bash
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_ENDPOINT='https://your-resource.openai.azure.com/'
export AZURE_OPENAI_API_KEY='your-azure-api-key-here'
export AZURE_OPENAI_DEPLOYMENT='your-deployment-name'
```

Optional - specify API version (default is 2024-02-15-preview):
```bash
export AZURE_OPENAI_API_VERSION='2024-02-15-preview'
```

## Step 3: Run the Calculator Agent

```bash
./start
```

You should see:
```
Step 4: Checking API Configuration...
Mode: Azure OpenAI
✓ AZURE_OPENAI_ENDPOINT is set
✓ AZURE_OPENAI_API_KEY is set
✓ AZURE_OPENAI_DEPLOYMENT is set: your-deployment-name
```

## Complete Example

Here's a complete example with sample values:

```bash
# Navigate to the calculator directory
cd /Users/sherileepillay/calculator_venv

# Set Azure OpenAI configuration
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_ENDPOINT='https://my-company-openai.openai.azure.com/'
export AZURE_OPENAI_API_KEY='1234567890abcdef1234567890abcdef'
export AZURE_OPENAI_DEPLOYMENT='gpt-35-turbo'

# Run the agent
./start
```

## Supported Models

Common Azure OpenAI deployment names:
- `gpt-35-turbo` - GPT-3.5 Turbo
- `gpt-4` - GPT-4
- `gpt-4-32k` - GPT-4 with 32K context
- `gpt-4o` - GPT-4 Optimized

Make sure your deployment name matches exactly what you set up in Azure Portal.

## Troubleshooting

### "Azure OpenAI configuration incomplete"
- Double-check all environment variables are set
- Run `env | grep AZURE` to see what's configured

### "Deployment not found"
- Verify the deployment name matches Azure Portal exactly
- Check the deployment is in "Succeeded" state in Azure

### "Authentication failed"
- Verify your API key is correct
- Try using Key 2 if Key 1 doesn't work
- Check the key hasn't been regenerated

### "Endpoint not accessible"
- Ensure the endpoint URL includes `https://`
- Verify the endpoint doesn't have trailing slashes
- Check your network can access Azure services

## Switching Back to Standard OpenAI

To switch back to standard OpenAI:

```bash
unset USE_AZURE_OPENAI
export OPENAI_API_KEY='sk-your-openai-key'
./start
```

## Environment Variable Reference

| Variable | Required | Example | Description |
|----------|----------|---------|-------------|
| `USE_AZURE_OPENAI` | Yes | `true` | Enable Azure OpenAI mode |
| `AZURE_OPENAI_ENDPOINT` | Yes | `https://my-resource.openai.azure.com/` | Your Azure OpenAI endpoint |
| `AZURE_OPENAI_API_KEY` | Yes | `abc123...` | Your Azure OpenAI API key |
| `AZURE_OPENAI_DEPLOYMENT` | Yes | `gpt-35-turbo` | Your model deployment name |
| `AZURE_OPENAI_API_VERSION` | No | `2024-02-15-preview` | API version (has default) |

## Persistent Configuration

To avoid setting these every time, add them to your shell profile:

**For bash (~/.bashrc or ~/.bash_profile):**
```bash
echo 'export USE_AZURE_OPENAI=true' >> ~/.bashrc
echo 'export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"' >> ~/.bashrc
echo 'export AZURE_OPENAI_API_KEY="your-key"' >> ~/.bashrc
echo 'export AZURE_OPENAI_DEPLOYMENT="your-deployment"' >> ~/.bashrc
source ~/.bashrc
```

**For zsh (~/.zshrc):**
```bash
echo 'export USE_AZURE_OPENAI=true' >> ~/.zshrc
echo 'export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"' >> ~/.zshrc
echo 'export AZURE_OPENAI_API_KEY="your-key"' >> ~/.zshrc
echo 'export AZURE_OPENAI_DEPLOYMENT="your-deployment"' >> ~/.zshrc
source ~/.zshrc
```
