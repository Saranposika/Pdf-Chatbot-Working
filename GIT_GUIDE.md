# Git & GitHub Setup Guide

## Understanding Git

**Git** = Version control (tracks changes in your code)
**GitHub** = Cloud storage for your Git repositories

---

## Initial Git Setup (First Time)

### Step 1: Configure Git

```bash
# Set your name (what appears in commits)
git config --global user.name "Your Name"

# Set your email (GitHub account email)
git config --global user.email "your-email@gmail.com"
```

### Step 2: Initialize Repository

Navigate to your project and initialize Git:

```bash
cd /Users/saranposika/Downloads/pdf\ chunking/pdf-rag-chatbot

# Initialize Git repository
git init

# Verify Git is initialized (you should see a .git folder)
ls -la
```

---

## Making Your First Commit

### Step 1: Check Status

```bash
git status
```

You'll see all files that aren't tracked yet (in red).

### Step 2: Add Files

```bash
# Add ALL files
git add .

# Or add specific files
git add frontend/index.html
git add backend/app.py
```

### Step 3: Create Commit

```bash
# Create commit with message
git commit -m "Initial commit: PDF RAG Chatbot"
```

### Step 4: Check Commit

```bash
# See commit history
git log

# You should see your commit with author name
```

---

## Push to GitHub

### Step 1: Create GitHub Repository

1. Go to https://github.com
2. Log in to your account
3. Click "+" → "New repository"
4. **Repository name:** `pdf-rag-chatbot`
5. **Description:** PDF RAG Chatbot with Ollama and OpenAI Fallback
6. **Public** or **Private** (your choice)
7. **Do NOT** initialize with README (you have one)
8. Click "Create repository"

### Step 2: Connect Local to GitHub

GitHub will show commands. Run them:

```bash
# Add remote (connects your local repo to GitHub)
git remote add origin https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git

# Rename branch to main (if not already)
git branch -M main

# Push code to GitHub
git push -u origin main
```

**Replace `YOUR_USERNAME` with your GitHub username**

### Step 3: Verify

1. Go to your GitHub repository
2. You should see all your files there!

---

## Common Git Workflows

### Making Changes

**After you modify files:**

```bash
# See what changed
git status

# Add changes
git add .

# Commit with message describing what changed
git commit -m "Fix: Update embedding similarity threshold"

# Push to GitHub
git push
```

### Creating Branches

**For trying new features without affecting main:**

```bash
# Create and switch to new branch
git checkout -b add-mongodb-storage

# Make changes, commit
git add .
git commit -m "Add MongoDB integration"

# Push branch to GitHub
git push -u origin add-mongodb-storage

# Later, on GitHub, create "Pull Request" to merge back to main
```

### Pulling Changes

**If working on multiple computers:**

```bash
# Get latest changes from GitHub
git pull
```

---

## Important: Never Commit These Files

Make sure `.gitignore` contains:

```
.env                    # Never commit API keys!
venv/                   # Never commit virtual environment
__pycache__/
*.pyc
backend/uploads/        # Don't commit uploaded PDFs
```

Check if `.gitignore` has these:

```bash
cat .gitignore
```

---

## Useful Git Commands

```bash
# See commit history
git log

# See changes in files
git diff

# Undo last commit (keeps changes)
git reset --soft HEAD~1

# Undo last commit (removes changes)
git reset --hard HEAD~1

# Stash changes temporarily
git stash

# Delete a branch
git branch -d branch-name
```

---

## GitHub Features

### Issues (Track bugs/features)
1. Go to your repo
2. Click "Issues"
3. "New Issue" to report bugs or request features

### Discussions (Chat about project)
1. Go to "Discussions"
2. Great for community feedback

### Releases (Tag versions)
1. Go to "Releases"
2. "Create a new release"
3. Tag version like `v1.0.0`

### GitHub Actions (Automate tasks)
1. Create `.github/workflows/` folder
2. Create workflow files to auto-run tests, deploy, etc.

---

## Tips

1. **Commit frequently** - Small, focused commits are easier to track
2. **Write clear messages** - Future you will thank you
3. **Use branches** - Keep main branch stable
4. **Pull before push** - Get latest changes first
5. **Read .gitignore** - Make sure sensitive files aren't committed

---

## Help!

```bash
# Get help on any git command
git help commit
git help push
git help branch
```

Or visit https://git-scm.com/book

---

## Next: Deploy to Vercel

Once pushed to GitHub, follow `DEPLOYMENT.md` to deploy!
