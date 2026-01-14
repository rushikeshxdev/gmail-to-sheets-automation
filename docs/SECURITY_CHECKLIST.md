# Security Checklist - Before Pushing to GitHub

**CRITICAL:** Review this checklist before pushing to GitHub to ensure no sensitive data is exposed.

---

## 🔒 Files Protected by .gitignore

These files will NOT be pushed to GitHub (already configured):

- ✅ `credentials/credentials.json` - OAuth client secrets
- ✅ `credentials/token.json` - Access tokens  
- ✅ `config.py` - Your actual spreadsheet ID
- ✅ `processed_ids.json` - Email IDs from your inbox
- ✅ `__pycache__/` - Python cache files
- ✅ `*.pyc` - Compiled Python files

---

## 📸 Screenshot Security Review

**BEFORE pushing, manually review each screenshot:**

### 1. Project-Structure.png
**Check for:**
- ❌ No file contents visible (just folder structure)
- ❌ No terminal commands showing credentials
- ✅ Should only show folder/file names

**Action:** Open and review this file now!

---

### 2. Spreadsheet1.png & Spreadsheet2.png
**Check for:**
- ❌ Spreadsheet ID in URL bar (blur if visible)
- ❌ Personal email addresses in "From" column (OK if you want them public)
- ❌ Sensitive email content
- ✅ Generic email data is OK

**Action:** Open and review these files now!

**If spreadsheet ID is visible in URL:**
```
Option 1: Blur the URL bar using image editor
Option 2: Crop the screenshot to exclude URL bar
Option 3: Accept that spreadsheet ID will be public (it's not highly sensitive)
```

---

### 3. Terminal-log.png
**Check for:**
- ❌ OAuth client secrets in output
- ❌ Access tokens in output
- ❌ Full file paths showing your username (minor concern)
- ✅ Generic processing output is OK

**Action:** Open and review this file now!

---

### 4. Processed_ids.png
**Check for:**
- ❌ Email IDs are visible (these are Gmail message IDs)
- ✅ This is generally OK - email IDs are not highly sensitive
- ✅ They don't reveal email content or senders

**Action:** Open and review this file now!

**Note:** Email IDs alone cannot be used to access your emails without authentication.

---

### 5. Gmail-Inbox.png
**Check for:**
- ❌ Personal email addresses visible
- ❌ Sensitive email subjects
- ❌ Email content previews
- ✅ Generic inbox view is OK

**Action:** Open and review this file now!

**If sensitive data visible:**
```
Option 1: Blur sensitive parts using image editor
Option 2: Retake screenshot with test emails
Option 3: Remove this screenshot from proof folder
```

---

## 🔍 Manual Verification Steps

### Step 1: Check .gitignore is Working

```powershell
cd gmail-to-sheets

# These commands should output the filename if properly ignored:
git check-ignore credentials/credentials.json
git check-ignore credentials/token.json
git check-ignore config.py
git check-ignore processed_ids.json
```

**Expected output:**
```
credentials/credentials.json
credentials/token.json
config.py
processed_ids.json
```

**If no output:** The file is NOT being ignored! Fix .gitignore!

---

### Step 2: Verify What Will Be Committed

```powershell
git add .
git status
```

**Look for these files in GREEN (will be committed):**
- ✅ src/*.py files
- ✅ config.example.py
- ✅ README.md and other docs
- ✅ requirements.txt
- ✅ .gitignore
- ✅ proof/*.png files

**These should NOT appear (or be in RED):**
- ❌ credentials/credentials.json
- ❌ credentials/token.json
- ❌ config.py
- ❌ processed_ids.json

**If you see sensitive files in GREEN:**
```powershell
# Remove from staging
git reset HEAD credentials/credentials.json
git reset HEAD config.py
git reset HEAD processed_ids.json

# Verify .gitignore
cat .gitignore
```

---

### Step 3: Review config.example.py

```powershell
cat config.example.py
```

**Verify:**
- ✅ SPREADSHEET_ID = "YOUR_SPREADSHEET_ID_HERE" (placeholder)
- ✅ No actual spreadsheet ID
- ✅ No API keys or secrets

---

### Step 4: Check for Hardcoded Secrets in Code

Search for potential secrets in code:

```powershell
# Search for potential API keys
Select-String -Path src/*.py -Pattern "AIza|GOCSPX|client_secret"

# Search for email addresses
Select-String -Path src/*.py -Pattern "@gmail.com"

# Search for spreadsheet IDs
Select-String -Path src/*.py -Pattern "1gLQ07Zwe8LXgPSWqY6cU4JG57aAA9cYlBCii2zRv3Qw"
```

**Expected:** No matches (all secrets should be in config.py or credentials.json)

---

## 🚨 What to Do If You Find Sensitive Data

### In Screenshots:

**Option 1: Edit the image**
- Use Paint, GIMP, or Photoshop
- Blur or black out sensitive areas
- Save and replace original

**Option 2: Retake screenshot**
- Use test data
- Blur browser URL bar
- Avoid showing sensitive information

**Option 3: Remove screenshot**
- Delete from proof/ folder
- Update proof/README.md
- Explain in submission that screenshot was removed for privacy

---

### In Code Files:

**If you find hardcoded secrets:**

1. **Move to config.py:**
   ```python
   # Bad (in source file)
   SPREADSHEET_ID = "1gLQ07Zwe8LXgPSWqY6cU4JG57aAA9cYlBCii2zRv3Qw"
   
   # Good (in config.py)
   from config import SPREADSHEET_ID
   ```

2. **Ensure config.py is in .gitignore**

3. **Update config.example.py with placeholder**

---

## ✅ Final Security Checklist

Before running `git push`:

- [ ] Reviewed ALL screenshots manually
- [ ] Blurred/removed any sensitive data in screenshots
- [ ] Verified .gitignore is working (`git check-ignore` test)
- [ ] Ran `git status` - no sensitive files in green
- [ ] Checked config.example.py has placeholders only
- [ ] Searched code for hardcoded secrets (none found)
- [ ] Verified credentials/ folder only has .gitkeep in Git
- [ ] Confirmed processed_ids.json is ignored
- [ ] Ready to push safely!

---

## 📋 What's Safe to Share Publicly

### ✅ Safe to Share:
- Source code (no secrets embedded)
- Documentation
- Architecture diagrams
- Setup instructions
- Requirements.txt
- .gitignore file
- config.example.py (with placeholders)
- Screenshots (after review and blurring)

### ⚠️ Moderately Sensitive (Your Choice):
- Spreadsheet ID (in screenshots)
  - Not highly sensitive
  - Anyone with ID can only view if you've shared the sheet
  - Consider blurring if concerned
  
- Email IDs (in processed_ids.json)
  - Not highly sensitive
  - Cannot access emails without authentication
  - Already excluded by .gitignore

- Your email address (rushirandive09@gmail.com)
  - Already public in documentation
  - OK to share for professional purposes

### ❌ NEVER Share:
- OAuth client secrets (credentials.json)
- Access tokens (token.json)
- API keys
- Passwords
- Private keys

---

## 🔐 After Pushing to GitHub

### Verify Security:

1. **Visit your repository:**
   ```
   https://github.com/YOUR_USERNAME/gmail-to-sheets-automation
   ```

2. **Check these files are NOT visible:**
   - credentials/credentials.json
   - credentials/token.json
   - config.py
   - processed_ids.json

3. **If you see sensitive files:**
   ```powershell
   # Remove from repository
   git rm --cached path/to/sensitive/file
   git commit -m "Remove sensitive file"
   git push -f origin main
   
   # Then regenerate credentials if exposed
   ```

4. **Review screenshots on GitHub:**
   - Click through proof/ folder
   - Verify no sensitive data visible
   - Check image quality is good

---

## 🆘 Emergency: Exposed Credentials

**If you accidentally pushed credentials.json:**

### Immediate Actions:

1. **Remove from GitHub:**
   ```powershell
   git rm --cached credentials/credentials.json
   git commit -m "Remove exposed credentials"
   git push -f origin main
   ```

2. **Revoke OAuth credentials:**
   - Go to: https://console.cloud.google.com/
   - Navigate to: APIs & Services → Credentials
   - Delete the exposed OAuth 2.0 Client ID
   - Create new credentials
   - Download new credentials.json

3. **Update .gitignore:**
   - Ensure credentials.json is listed
   - Commit and push .gitignore

4. **Verify removal:**
   - Check GitHub repository
   - Confirm file is gone
   - Check commit history (may still be there)

5. **If in commit history:**
   - Consider making repository private
   - Or use git filter-branch (advanced)
   - Or create new repository with clean history

---

## 📞 Questions?

**Before pushing, if unsure:**
- Review GITHUB_SETUP.md
- Check TROUBLESHOOTING.md
- When in doubt, DON'T push - ask for help first

**Better safe than sorry!**

---

**Last Updated:** January 14, 2026  
**Author:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com
