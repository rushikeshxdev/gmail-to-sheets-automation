# Troubleshooting Guide - Gmail-to-Sheets

Common issues and solutions for the Gmail-to-Sheets automation system.

---

## 🔐 Authentication Issues

### Issue 1: "Error 403: access_denied"

**Symptom:**
```
Error 403: access_denied
Internship-Project has not completed the Google verification process
```

**Cause:**
Your Google Cloud project is in testing mode and your email is not added as a test user.

**Solution:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project
3. Navigate to "APIs & Services" → "OAuth consent screen"
4. Scroll to "Test users"
5. Click "Add Users"
6. Add your email: `rushirandive09@gmail.com`
7. Save changes
8. Try authentication again

---

### Issue 2: "Insufficient scopes"

**Symptom:**
```
HttpError 403: Insufficient Permission
Request had insufficient authentication scopes
```

**Cause:**
Required scopes are not configured in OAuth consent screen.

**Solution:**
1. Go to Google Cloud Console → OAuth consent screen
2. Click "Edit App"
3. Go to "Scopes" section
4. Add these scopes:
   - `https://www.googleapis.com/auth/gmail.modify`
   - `https://www.googleapis.com/auth/spreadsheets`
5. Save changes
6. Delete `credentials/token.json`
7. Run the script again to re-authenticate

---

### Issue 3: "Port already in use"

**Symptom:**
```
OSError: [WinError 10048] Only one usage of each socket address is normally permitted
```

**Cause:**
Port 8080 is already in use by another application.

**Solution:**
The code already handles this by using `port=0` (automatic port selection). If you still see this error:

1. Check if another instance is running:
   ```bash
   # Windows
   netstat -ano | findstr :8080
   
   # Kill the process
   taskkill /PID <process_id> /F
   ```

2. Or modify `oauth_handler.py`:
   ```python
   # Use port 0 for automatic selection
   self.credentials = flow.run_local_server(port=0, ...)
   ```

---

### Issue 4: "Token has been expired or revoked"

**Symptom:**
```
google.auth.exceptions.RefreshError: Token has been expired or revoked
```

**Cause:**
Your OAuth token is invalid or has been revoked.

**Solution:**
1. Delete the token file:
   ```bash
   rm credentials/token.json
   ```

2. Run the script again:
   ```bash
   python src/main.py
   ```

3. Complete the OAuth flow in the browser

---

## 📧 Gmail API Issues

### Issue 5: "No unread emails found"

**Symptom:**
```
Found 0 unread emails
Nothing to process
```

**Cause:**
All emails in your inbox are already marked as read.

**Solution:**
1. Check Gmail inbox for unread emails
2. If needed, mark some emails as unread:
   - Open Gmail
   - Select emails
   - Click "Mark as unread" button
3. Run the script again

---

### Issue 6: "Gmail API quota exceeded"

**Symptom:**
```
HttpError 429: Quota exceeded for quota metric 'Queries' and limit 'Queries per day'
```

**Cause:**
You've exceeded the Gmail API daily quota (usually 1 billion quota units per day).

**Solution:**
1. Wait 24 hours for quota to reset
2. Check your quota usage:
   - Go to Google Cloud Console
   - Navigate to "APIs & Services" → "Dashboard"
   - Click on "Gmail API"
   - View quota usage

3. For production use, request quota increase:
   - Go to "Quotas" page
   - Select Gmail API quotas
   - Click "Edit Quotas"
   - Request increase

---

### Issue 7: "Cannot fetch email details"

**Symptom:**
```
Error fetching email details: HttpError 404
```

**Cause:**
Email was deleted or moved while processing.

**Solution:**
This is handled automatically by the code. The email is skipped and processing continues. No action needed.

---

## 📊 Google Sheets Issues

### Issue 8: "Permission denied to spreadsheet"

**Symptom:**
```
HttpError 403: PERMISSION_DENIED
The caller does not have permission
```

**Cause:**
The spreadsheet is not shared with your authenticated Google account.

**Solution:**
1. Open the spreadsheet in Google Sheets
2. Click "Share" button
3. Add your email: `rushirandive09@gmail.com`
4. Set permission to "Editor"
5. Click "Send"
6. Run the script again

---

### Issue 9: "Spreadsheet not found"

**Symptom:**
```
HttpError 404: Requested entity was not found
```

**Cause:**
The spreadsheet ID in `config.py` is incorrect or the spreadsheet was deleted.

**Solution:**
1. Open your Google Sheet
2. Copy the spreadsheet ID from the URL:
   ```
   https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit
   ```

3. Update `config.py`:
   ```python
   SPREADSHEET_ID = "your-correct-spreadsheet-id"
   ```

4. Run the script again

---

### Issue 10: "Sheet not found"

**Symptom:**
```
HttpError 400: Unable to parse range: Gmail-Automation-Logs!A:D
```

**Cause:**
The sheet name doesn't exist in the spreadsheet.

**Solution:**
1. Open your Google Sheet
2. Create a new sheet named "Gmail-Automation-Logs"
3. Or update `config.py` with your sheet name:
   ```python
   SHEET_NAME = "Your-Sheet-Name"
   ```

---

## 💾 State Management Issues

### Issue 11: "State file corrupted"

**Symptom:**
```
JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

**Cause:**
The `processed_ids.json` file is corrupted or empty.

**Solution:**
1. Delete the corrupted file:
   ```bash
   rm processed_ids.json
   ```

2. The script will create a new one automatically

3. Note: This will cause all emails to be reprocessed

---

### Issue 12: "Duplicates being created"

**Symptom:**
Same emails appear multiple times in the spreadsheet.

**Cause:**
State file is not being saved correctly or is being deleted.

**Solution:**
1. Check if `processed_ids.json` exists and is being updated:
   ```bash
   cat processed_ids.json
   ```

2. Verify file permissions:
   ```bash
   # Windows
   icacls processed_ids.json
   
   # Should have write permissions
   ```

3. Check the code in `state_manager.py`:
   - Ensure `save_state()` is called after each email
   - Verify atomic write operation is working

4. If issue persists, check logs for errors during state saving

---

## 🐍 Python Environment Issues

### Issue 13: "Module not found"

**Symptom:**
```
ModuleNotFoundError: No module named 'google'
```

**Cause:**
Required dependencies are not installed.

**Solution:**
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Verify installation:
   ```bash
   pip list | grep google
   ```

3. If using virtual environment, ensure it's activated:
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```

---

### Issue 14: "Python version incompatible"

**Symptom:**
```
SyntaxError: invalid syntax
```

**Cause:**
Using Python version older than 3.7.

**Solution:**
1. Check Python version:
   ```bash
   python --version
   ```

2. Upgrade to Python 3.7 or higher:
   - Download from [python.org](https://www.python.org/downloads/)
   - Or use package manager:
     ```bash
     # Windows (using Chocolatey)
     choco install python
     
     # Mac
     brew install python@3.11
     ```

3. Create new virtual environment with correct version:
   ```bash
   python3.11 -m venv venv
   ```

---

## 📁 File System Issues

### Issue 15: "Permission denied"

**Symptom:**
```
PermissionError: [Errno 13] Permission denied: 'processed_ids.json'
```

**Cause:**
File is locked by another process or insufficient permissions.

**Solution:**
1. Close any programs that might have the file open
2. Check file permissions:
   ```bash
   # Windows
   icacls processed_ids.json
   
   # Grant full control
   icacls processed_ids.json /grant Users:F
   ```

3. Run terminal as administrator (Windows)

4. If on Linux/Mac:
   ```bash
   chmod 644 processed_ids.json
   ```

---

### Issue 16: "File not found"

**Symptom:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'credentials/credentials.json'
```

**Cause:**
Credentials file is missing or in wrong location.

**Solution:**
1. Verify file exists:
   ```bash
   ls credentials/
   ```

2. Ensure file is named exactly `credentials.json`

3. Check file is in correct location:
   ```
   gmail-to-sheets/
   └── credentials/
       └── credentials.json  ← Should be here
   ```

4. If missing, download from Google Cloud Console:
   - Go to "APIs & Services" → "Credentials"
   - Click on your OAuth 2.0 Client ID
   - Click "Download JSON"
   - Rename to `credentials.json`
   - Move to `credentials/` folder

---

## 🔧 Configuration Issues

### Issue 17: "Invalid configuration"

**Symptom:**
```
ValueError: SPREADSHEET_ID is not set in config.py
```

**Cause:**
Configuration values are missing or invalid.

**Solution:**
1. Open `config.py`

2. Verify all required values are set:
   ```python
   SPREADSHEET_ID = "your-spreadsheet-id"  # Must not be empty
   SHEET_NAME = "Gmail-Automation-Logs"
   CREDENTIALS_FILE = "credentials/credentials.json"
   TOKEN_FILE = "credentials/token.json"
   ```

3. Ensure no typos in variable names

4. Save the file and run again

---

## 🌐 Network Issues

### Issue 18: "Connection timeout"

**Symptom:**
```
requests.exceptions.ConnectionError: Connection timeout
```

**Cause:**
Network connectivity issues or firewall blocking requests.

**Solution:**
1. Check internet connection

2. Verify you can access Google APIs:
   ```bash
   ping www.googleapis.com
   ```

3. Check firewall settings:
   - Allow Python through firewall
   - Allow HTTPS (port 443) connections

4. If behind proxy, configure proxy settings:
   ```python
   # In oauth_handler.py
   import os
   os.environ['HTTP_PROXY'] = 'http://proxy.example.com:8080'
   os.environ['HTTPS_PROXY'] = 'http://proxy.example.com:8080'
   ```

---

### Issue 19: "SSL certificate verification failed"

**Symptom:**
```
SSLError: [SSL: CERTIFICATE_VERIFY_FAILED]
```

**Cause:**
SSL certificate verification issues.

**Solution:**
1. Update certificates:
   ```bash
   pip install --upgrade certifi
   ```

2. If on Mac, run certificate installer:
   ```bash
   /Applications/Python\ 3.x/Install\ Certificates.command
   ```

3. As last resort (not recommended for production):
   ```python
   # Disable SSL verification (ONLY for testing)
   import ssl
   ssl._create_default_https_context = ssl._create_unverified_context
   ```

---

## 🐛 Runtime Errors

### Issue 20: "Script hangs indefinitely"

**Symptom:**
Script runs but never completes, no output.

**Cause:**
Infinite loop or waiting for user input.

**Solution:**
1. Press Ctrl+C to stop the script

2. Check for:
   - OAuth browser window waiting for user action
   - Network requests timing out
   - Large number of emails being processed

3. Add timeout to API calls:
   ```python
   # In gmail_service.py
   results = service.users().messages().list(
       userId='me',
       q=query,
       maxResults=100
   ).execute(timeout=30)  # Add timeout
   ```

---

### Issue 21: "Memory error"

**Symptom:**
```
MemoryError: Unable to allocate memory
```

**Cause:**
Processing too many emails at once or very large email content.

**Solution:**
1. Process emails in smaller batches:
   ```python
   # In config.py
   MAX_RESULTS = 50  # Reduce from 100
   ```

2. Clear processed emails from memory:
   ```python
   # In main.py
   del email_data  # After processing each email
   ```

3. Increase system memory or close other applications

---

## 📝 Data Issues

### Issue 22: "Email content is garbled"

**Symptom:**
Email content in spreadsheet shows strange characters or encoding issues.

**Cause:**
Character encoding problems.

**Solution:**
Already handled in the code with UTF-8 encoding. If still seeing issues:

1. Check email source encoding

2. Update `email_parser.py`:
   ```python
   # Force UTF-8 encoding
   text = text.encode('utf-8', errors='ignore').decode('utf-8')
   ```

---

### Issue 23: "HTML tags in content"

**Symptom:**
Email content shows HTML tags like `<div>`, `<p>`, etc.

**Cause:**
HTML to plain text conversion not working.

**Solution:**
Already handled with BeautifulSoup. If still seeing issues:

1. Verify BeautifulSoup is installed:
   ```bash
   pip install beautifulsoup4 lxml
   ```

2. Check `email_parser.py` has HTML conversion:
   ```python
   def _html_to_plain_text(self, html_content: str) -> str:
       soup = BeautifulSoup(html_content, 'lxml')
       # ... conversion logic
   ```

---

## 🔍 Debugging Tips

### Enable Debug Logging

Add to `main.py`:
```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### Check API Responses

Add print statements:
```python
# In gmail_service.py
print(f"API Response: {response}")
```

### Verify State File

Check contents:
```bash
cat processed_ids.json | python -m json.tool
```

### Test Individual Components

Test each service separately:
```bash
python test_oauth.py
python test_gmail_service.py
python test_sheets_service.py
python test_email_parser.py
python test_state_manager.py
```

---

## 🆘 Still Having Issues?

### Checklist:
- [ ] Python 3.7+ installed
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] credentials.json in correct location
- [ ] Spreadsheet ID correct in config.py
- [ ] Spreadsheet shared with your email
- [ ] Test user added in Google Cloud Console
- [ ] Required scopes configured
- [ ] Internet connection working
- [ ] No firewall blocking requests

### Get Help:
1. Check error message carefully
2. Search error message online
3. Review Google API documentation
4. Check Google Cloud Console for API status
5. Verify all configuration values

### Common Quick Fixes:
```bash
# 1. Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt

# 2. Delete and recreate token
rm credentials/token.json
python src/main.py

# 3. Reset state file
rm processed_ids.json
python src/main.py

# 4. Check Python version
python --version  # Should be 3.7+

# 5. Verify file structure
tree gmail-to-sheets  # or ls -R
```

---

## 📚 Additional Resources

- [Gmail API Documentation](https://developers.google.com/gmail/api)
- [Google Sheets API Documentation](https://developers.google.com/sheets/api)
- [OAuth 2.0 Documentation](https://developers.google.com/identity/protocols/oauth2)
- [Python Google API Client](https://github.com/googleapis/google-api-python-client)

---

**Last Updated:** January 14, 2026  
**Author:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com
