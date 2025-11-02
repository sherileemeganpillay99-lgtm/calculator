# Git Push Guide

Your calculator agent has been committed to git locally. Now you need to push it to a remote repository.

## Current Status

✅ Git repository initialized
✅ All files committed locally
⏳ Ready to push to remote

## Option 1: Push to GitHub (Recommended)

### Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `calculator-agent` (or your preferred name)
3. Description: "LlamaIndex Calculator Agent with Azure OpenAI support"
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **"Create repository"**

### Step 2: Add Remote and Push

GitHub will show you commands. Use these:

```bash
git remote add origin https://github.com/YOUR_USERNAME/calculator-agent.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### Step 3: Verify

Visit your repository URL to see your files:
```
https://github.com/YOUR_USERNAME/calculator-agent
```

## Option 2: Push to GitLab

### Step 1: Create a GitLab Repository

1. Go to https://gitlab.com/projects/new
2. Project name: `calculator-agent`
3. Visibility: Choose Public or Private
4. Uncheck "Initialize repository with a README"
5. Click **"Create project"**

### Step 2: Add Remote and Push

```bash
git remote add origin https://gitlab.com/YOUR_USERNAME/calculator-agent.git
git branch -M main
git push -u origin main
```

## Option 3: Push to Azure DevOps

### Step 1: Create an Azure Repo

1. Go to https://dev.azure.com
2. Create a new project
3. Navigate to Repos → Files
4. Choose "Import a repository" or create a new one

### Step 2: Add Remote and Push

```bash
git remote add origin https://YOUR_ORG@dev.azure.com/YOUR_ORG/YOUR_PROJECT/_git/calculator-agent
git push -u origin main
```

## Quick Commands Reference

### Check Current Status
```bash
git status
git log --oneline
```

### View Remote
```bash
git remote -v
```

### Add Remote (choose one)
```bash
# GitHub
git remote add origin https://github.com/USERNAME/REPO.git

# GitLab
git remote add origin https://gitlab.com/USERNAME/REPO.git

# Azure DevOps
git remote add origin https://ORG@dev.azure.com/ORG/PROJECT/_git/REPO
```

### Push to Remote
```bash
git push -u origin main
```

## What's Included in the Commit

Your commit includes:
- ✅ calculator_agent.py - Main agent with Azure OpenAI support
- ✅ start - Startup script
- ✅ test_calculator.py - Calculator tests
- ✅ requirements.txt - Python dependencies
- ✅ README.md - Project overview
- ✅ SETUP.md - Setup instructions
- ✅ AZURE_SETUP.md - Azure OpenAI guide
- ✅ .gitignore - Excludes virtual env and sensitive files

## What's NOT Included (Protected by .gitignore)

Your .gitignore protects:
- ❌ Virtual environment files (bin/, lib/, etc.)
- ❌ API keys and credentials (.env files)
- ❌ Python cache files
- ❌ IDE configuration
- ❌ OS-specific files (.DS_Store, etc.)

## Need Help?

### Authentication Issues

If you get authentication errors when pushing:

**For GitHub:**
- Use a Personal Access Token instead of password
- Generate at: https://github.com/settings/tokens
- Use token as password when prompted

**For HTTPS:**
```bash
git config --global credential.helper store
```

**For SSH (more secure):**
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to ssh-agent
ssh-add ~/.ssh/id_ed25519

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key
```

Then use SSH URL:
```bash
git remote set-url origin git@github.com:USERNAME/REPO.git
```

## Next Steps

After pushing:
1. ✅ Your code will be backed up remotely
2. ✅ Others can clone and use your calculator agent
3. ✅ You can collaborate with others
4. ✅ GitHub/GitLab will display your README.md

## Example: Complete GitHub Push

```bash
# 1. Create repo on github.com (don't initialize with any files)

# 2. Add remote
git remote add origin https://github.com/sherileepillay/calculator-agent.git

# 3. Push
git push -u origin main

# 4. Visit your repo
# https://github.com/sherileepillay/calculator-agent
```

Done! 🎉
