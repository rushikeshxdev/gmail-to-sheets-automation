# GitHub Setup Guide - Gmail-to-Sheets

Complete guide to push your Gmail-to-Sheets project to GitHub manually.

---

## 🔒 Security Check - BEFORE Pushing to GitHub

### ✅ Files That Are Safe to Push (Already Configured)

The `.gitignore` file is configured to protect:
- ✅ `credentials/credentials.json` - OAuth secrets
- ✅ `credentials/token.json` - Access tokens
- ✅ `config.py` - Your actual spreadsheet ID
- ✅ `processed_ids.json` - Email IDs
- ✅ `__pycache__/` - Python cache files

### ✅ What WILL Be Pushed (Public)

- ✅ All source code in `src/`
- ✅ `config.example.py` - Template with placeholders
- ✅ Documentation files (README.md, etc.)
- ✅ `requirements.txt`
- ✅ `.gitignore`
- ✅ Screenshots in `proof/` folder (verify no sensitive data!)

### ⚠️ IMPORTANT: Check Screenshots

Before pushing, verify your screenshots don't show:
- ❌ OAuth client secrets
- ❌ API keys
- ❌ Full spreadsheet IDs (partial is OK)
- ❌ Email addresses (unless you want them public)
- ❌ Personal information

**Action Required:** Review each screenshot in `proof/` folder!

---

## 📋 Pre-Push Checklist

Run these commands to verify everything is clean:

```powershell
# 1. Navigate to project folder
cd gmail-to-sheets

# 2. Check what will be committed
git status

# 3. Verify sensitive files are ignored
git check-ignore credentials/credentials.json
git check-ignore credentials/token.json
git check-ignore config.py
git check-ignore processed_ids.json

# Should output the filenames if properly ignored
```

---

## 🚀 Manual GitHub Push - Step by Step

### Step 1: Create GitHub Repository

1. **Go to GitHub:**
   - Open browser: https://github.com
   - Log in to your account

2. **Create New Repository:**
   - Click the "+" icon (top right)
   - Select "New repository"

3. **Repository Settings:**
   - **Repository name:** `gmail-to-sheets-automation`
   - **Description:** `Python automation system that reads unread emails from Gmail and logs them to Google Sheets using OAuth 2.0`
   - **Visibility:** 
     - ✅ **Public** (recommended for portfolio/internship)
     - OR Private (if you prefer)
   - **Initialize repository:**
     - ❌ DO NOT check "Add a README file"
     - ❌ DO NOT add .gitignore
     - ❌ DO NOT choose a license
   - Click "Create repository"

4. **Copy Repository URL:**
   - You'll see a page with setup instructions
   - Copy the HTTPS URL (looks like):
     ```
     https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git
     ```

---

### Step 2: Initialize Git in Your Project

Open PowerShell in your project folder:

```powershell
# Navigate to project folder
cd C:\Users\RUSHIKESH\Desktop\gmail-to-sheets\gmail-to-sheets

# Initialize git repository
git init

# Output should be:
# Initialized empty Git repository in ...
```

---

### Step 3: Configure Git (First Time Only)

If you haven't configured Git before:

```powershell
# Set your name (will appear in commits)
git config --global user.name "Rushikesh Randive"

# Set your email (use your GitHub email)
git config --global user.email "rushirandive09@gmail.com"

# Verify configuration
git config --global --list
```

---

### Step 4: Add Files to Git

```powershell
# Add all files (respecting .gitignore)
git add .

# Check what will be committed
git status

# You should see:
# - Green files (will be committed)
# - credentials/, config.py, processed_ids.json should NOT appear
```

**⚠️ CRITICAL CHECK:**

If you see `credentials/credentials.json` or `config.py` in green, STOP!

```powershell
# Remove them from staging
git reset HEAD credentials/credentials.json
git reset HEAD config.py
git reset HEAD processed_ids.json

# Verify .gitignore is working
cat .gitignore
```

---

### Step 5: Create First Commit

```powershell
# Commit with descriptive message
git commit -m "Initial commit: Gmail-to-Sheets automation system

- Implemented OAuth 2.0 authentication with user credentials
- Gmail API integration for fetching unread emails
- Google Sheets API integration for data logging
- Email parsing with HTML to plain text conversion
- Duplicate prevention using JSON-based state management
- Comprehensive documentation with architecture diagrams
- Tested with 300 real emails (100% success rate)"

# Output should show:
# [main (root-commit) xxxxxxx] Initial commit: Gmail-to-Sheets automation system
# XX files changed, XXXX insertions(+)
```

---

### Step 6: Connect to GitHub Repository

```powershell
# Add remote repository (replace with YOUR GitHub URL)
git remote add origin https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git

# Verify remote was added
git remote -v

# Output should show:
# origin  https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git (fetch)
# origin  https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git (push)
```

---

### Step 7: Push to GitHub

```powershell
# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main

# You may be prompted for GitHub credentials:
# - Username: your GitHub username
# - Password: use Personal Access Token (NOT your GitHub password)
```

**If you need a Personal Access Token:**

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name: "Gmail-to-Sheets Upload"
4. Select scopes: ✅ `repo` (full control of private repositories)
5. Click "Generate token"
6. **COPY THE TOKEN** (you won't see it again!)
7. Use this token as your password when pushing

---

### Step 8: Verify Upload

1. **Go to your GitHub repository:**
   ```
   https://github.com/YOUR_USERNAME/gmail-to-sheets-automation
   ```

2. **Check that you see:**
   - ✅ All source files in `src/` folder
   - ✅ `README.md` displayed on main page
   - ✅ `config.example.py` (NOT config.py)
   - ✅ Documentation files
   - ✅ `proof/` folder with screenshots

3. **Verify sensitive files are NOT there:**
   - ❌ `credentials/credentials.json` should NOT be visible
   - ❌ `config.py` should NOT be visible
   - ❌ `processed_ids.json` should NOT be visible

---

## 🔄 Making Updates After Initial Push

If you need to update files later:

```powershell
# 1. Make your changes to files

# 2. Check what changed
git status

# 3. Add changed files
git add .

# 4. Commit with message
git commit -m "Update: description of what you changed"

# 5. Push to GitHub
git push

# Done! Changes are now on GitHub
```

---

## 📝 Adding a Good README to GitHub

Your README.md is already excellent! But you can enhance it for GitHub:

### Add Badges (Optional)

Add these at the top of README.md:

```markdown
# Gmail-to-Sheets Automation System

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen.svg)

**Author:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com  
...
```

### Add Setup Instructions for GitHub Users

Add a section:

```markdown
## 🚀 Quick Start for GitHub Users

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git
   cd gmail-to-sheets-automation
   ```

2. Copy configuration template:
   ```bash
   cp config.example.py config.py
   ```

3. Update `config.py` with your spreadsheet ID

4. Follow setup instructions in README.md
```

---

## 🎯 Repository Settings (Optional)

### Add Topics

1. Go to your repository on GitHub
2. Click "⚙️ Settings" (or the gear icon near About)
3. Add topics:
   - `python`
   - `gmail-api`
   - `google-sheets-api`
   - `oauth2`
   - `automation`
   - `email-automation`

### Update Description

1. Click "⚙️" next to About
2. Add description:
   ```
   Python automation system that reads unread emails from Gmail and logs them to Google Sheets using OAuth 2.0 authentication
   ```
3. Add website (your live spreadsheet):
   ```
   https://docs.google.com/spreadsheets/d/1gLQ07Zwe8LXgPSWqY6cU4JG57aAA9cYlBCii2zRv3Qw/edit
   ```

---

## 🔐 Security Best Practices

### What to NEVER Push to GitHub

❌ **Never commit these files:**
- `credentials/credentials.json` - Contains OAuth client secrets
- `credentials/token.json` - Contains access tokens
- `config.py` - Contains your actual spreadsheet ID
- `processed_ids.json` - Contains email IDs
- Any file with API keys, passwords, or secrets

### If You Accidentally Push Sensitive Data

**STOP! Don't panic. Follow these steps:**

1. **Remove from Git history:**
   ```powershell
   # Remove file from Git (keeps local copy)
   git rm --cached credentials/credentials.json
   
   # Commit the removal
   git commit -m "Remove sensitive file"
   
   # Force push to GitHub
   git push -f origin main
   ```

2. **Regenerate credentials:**
   - Go to Google Cloud Console
   - Delete the old OAuth credentials
   - Create new credentials
   - Download new credentials.json

3. **Update .gitignore:**
   - Ensure the file is in .gitignore
   - Commit and push .gitignore update

---

## 📊 GitHub Repository Structure

After pushing, your repository will look like:

```
gmail-to-sheets-automation/
├── .gitignore                 # Git ignore rules
├── README.md                  # Main documentation
├── QUICK_CHECKLIST.md         # Submission checklist
├── SUBMISSION_GUIDE.md        # Submission instructions
├── TROUBLESHOOTING.md         # Common issues
├── VIDEO_SCRIPT.md            # Video demo script
├── START_HERE.md              # Quick start guide
├── GITHUB_SETUP.md            # This file
├── config.example.py          # Configuration template
├── requirements.txt           # Dependencies
├── check_setup.py             # Verification script
├── credentials/
│   └── .gitkeep              # Keeps folder in Git
├── proof/                     # Screenshots
│   ├── README.md
│   ├── Project-Structure.png
│   ├── Spreadsheet1.png
│   ├── Spreadsheet2.png
│   ├── Terminal-log.png
│   ├── Processed_ids.png
│   └── Gmail-Inbox.png
└── src/                       # Source code
    ├── __init__.py
    ├── main.py
    ├── gmail_service.py
    ├── sheets_service.py
    ├── email_parser.py
    ├── state_manager.py
    └── oauth_handler.py
```

**Files NOT in repository (protected by .gitignore):**
- ❌ `config.py`
- ❌ `credentials/credentials.json`
- ❌ `credentials/token.json`
- ❌ `processed_ids.json`
- ❌ `__pycache__/`

---

## 🎓 Using GitHub for Your Internship Submission

### Option 1: Public Repository

**Advantages:**
- ✅ Shows your work publicly (portfolio)
- ✅ Easy to share with recruiters
- ✅ Demonstrates open-source contribution
- ✅ Can be added to resume/LinkedIn

**How to submit:**
```
Include in your submission email:
"GitHub Repository: https://github.com/YOUR_USERNAME/gmail-to-sheets-automation"
```

### Option 2: Private Repository

**Advantages:**
- ✅ Keeps code private
- ✅ Control who can see it
- ✅ Can make public later

**How to submit:**
1. Add reviewer as collaborator:
   - Go to repository Settings → Collaborators
   - Add their GitHub username
2. Or provide access via email invitation

---

## 🆘 Common Issues

### Issue 1: "Permission denied (publickey)"

**Solution:**
Use HTTPS instead of SSH:
```powershell
git remote set-url origin https://github.com/YOUR_USERNAME/gmail-to-sheets-automation.git
```

### Issue 2: "Authentication failed"

**Solution:**
Use Personal Access Token instead of password:
1. Generate token: https://github.com/settings/tokens
2. Use token as password when pushing

### Issue 3: "Large files detected"

**Solution:**
Check if you're accidentally committing large files:
```powershell
git ls-files | ForEach-Object { Get-Item $_ } | Sort-Object Length -Descending | Select-Object -First 10
```

### Issue 4: "Merge conflict"

**Solution:**
If someone else made changes:
```powershell
git pull origin main
# Resolve conflicts
git add .
git commit -m "Resolve merge conflicts"
git push
```

---

## ✅ Final Checklist Before Pushing

- [ ] Reviewed all screenshots - no sensitive data visible
- [ ] `.gitignore` includes all sensitive files
- [ ] `config.example.py` created with placeholders
- [ ] Actual `config.py` is in `.gitignore`
- [ ] Credentials files are in `.gitignore`
- [ ] Test files removed (optional)
- [ ] README.md is complete and professional
- [ ] Ran `git status` - no sensitive files in green
- [ ] Created GitHub repository
- [ ] Copied repository URL
- [ ] Ready to push!

---

## 🎉 After Successful Push

1. **Verify on GitHub:**
   - Check all files are there
   - Verify README displays correctly
   - Confirm no sensitive data visible

2. **Share Your Work:**
   - Add to resume
   - Share on LinkedIn
   - Include in internship submission

3. **Keep It Updated:**
   - Fix any issues found
   - Add improvements
   - Update documentation

---

**You're ready to push to GitHub! Follow the steps above carefully.**

**Last Updated:** January 14, 2026  
**Author:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com
