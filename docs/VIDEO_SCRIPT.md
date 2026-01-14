# Video Demo Script - Gmail-to-Sheets Automation

**Duration:** 3-5 minutes  
**Candidate:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com

---

## 🎬 Video Structure

### Introduction (30 seconds)
### Project Overview (1 minute)
### Code Walkthrough (1 minute)
### Live Demo (2 minutes)
### Results & Conclusion (30 seconds)

---

## 📝 Full Script

### SCENE 1: Introduction (0:00 - 0:30)

**[Show yourself on camera or just screen]**

**Script:**
> "Hello! My name is Rushikesh Randive, and this is my submission for the internship assignment. I've built a Gmail-to-Sheets automation system that reads unread emails from Gmail and logs them into Google Sheets using Python and OAuth 2.0 authentication. Let me show you how it works."

**What to show:**
- Your face (optional) or project title screen
- Project name: "Gmail-to-Sheets Automation"
- Your name and email

---

### SCENE 2: Project Overview (0:30 - 1:30)

**[Show file explorer with project structure]**

**Script:**
> "First, let me show you the project structure. As you can see, I've followed the exact folder structure specified in the requirements. We have a src folder containing all the Python modules: gmail_service for Gmail API integration, sheets_service for Google Sheets API, email_parser for extracting email data, state_manager for duplicate prevention, and main.py that orchestrates everything."

**What to show:**
- File explorer with gmail-to-sheets folder expanded
- Highlight each file as you mention it:
  - src/gmail_service.py
  - src/sheets_service.py
  - src/email_parser.py
  - src/state_manager.py
  - src/main.py
  - credentials/ folder
  - config.py
  - requirements.txt

**Script (continued):**
> "The credentials folder stores OAuth tokens securely, and everything sensitive is properly gitignored. The config.py file contains the spreadsheet ID and other configuration constants."

---

### SCENE 3: Architecture Explanation (1:30 - 2:00)

**[Show README.md with architecture diagram]**

**Script:**
> "Here's the system architecture. The main orchestrator coordinates all services. It uses the Gmail service to fetch unread emails, the email parser to extract structured data, the sheets service to append data to Google Sheets, and the state manager to prevent duplicates using a JSON file that tracks processed email IDs."

**What to show:**
- Open README.md
- Scroll to architecture diagram (Mermaid diagram)
- Highlight the flow:
  - main.py → gmail_service → Gmail API
  - main.py → email_parser
  - main.py → sheets_service → Sheets API
  - main.py → state_manager → processed_ids.json

---

### SCENE 4: Key Code Highlights (2:00 - 2:30)

**[Show code in VS Code]**

**Script:**
> "Let me quickly show you some key implementation details. Here's the OAuth handler that manages authentication with automatic token refresh. And here's the state manager that implements duplicate prevention using atomic file operations to prevent corruption."

**What to show:**
- Open src/oauth_handler.py
- Highlight the `authenticate()` method
- Open src/state_manager.py
- Highlight the `is_processed()` and `save_state()` methods
- Briefly show the atomic write operation (temp file + rename)

**Script (continued):**
> "The system uses atomic writes to ensure state consistency even if the program crashes mid-execution."

---

### SCENE 5: Live Execution (2:30 - 4:00)

**[Show terminal and browser]**

**Script:**
> "Now let's run the system. I'll execute the main script."

**What to show:**
- Open terminal in gmail-to-sheets folder
- Type: `python src/main.py`
- Press Enter

**Script (while running):**
> "The system authenticates using OAuth 2.0. Since I've already authenticated, it uses the saved token. Now it's fetching unread emails from my Gmail inbox..."

**What to show:**
- Terminal output showing:
  - "OAuth authentication successful"
  - "Fetching unread emails..."
  - "Found X unread emails"
  - "Processing emails..."
  - Progress for each email

**Script (continued):**
> "As you can see, it's processing each email one by one, extracting the sender, subject, date, and content, then appending it to the Google Sheet. After each email is processed, it's marked as read in Gmail and the email ID is saved to prevent duplicate processing."

**What to show:**
- Terminal showing processing progress
- Each email being processed with success checkmarks

**Script (when complete):**
> "And there we go! Processing complete. Let's look at the results."

**What to show:**
- Final summary in terminal:
  ```
  ✅ Processing Complete!
  📊 Emails fetched: 5
  ✅ Emails processed: 5
  ⏭️  Emails skipped: 0
  ❌ Emails failed: 0
  ```

---

### SCENE 6: Results Verification (4:00 - 4:30)

**[Show Google Sheets]**

**Script:**
> "Now let's verify the data in Google Sheets. As you can see, all the emails have been logged with the sender, subject, date, and content in separate columns. The data is clean and properly formatted."

**What to show:**
- Open Google Sheets: https://docs.google.com/spreadsheets/d/1gLQ07Zwe8LXgPSWqY6cU4JG57aAA9cYlBCii2zRv3Qw/edit
- Show multiple rows of data
- Scroll to show more entries
- Highlight the 4 columns: From, Subject, Date, Content

**Script (continued):**
> "Let me show you the state file that prevents duplicates."

**What to show:**
- Open processed_ids.json in text editor
- Show the array of email IDs
- Show the count field

**Script (continued):**
> "This file contains all the email IDs that have been processed. If I run the script again, it will skip these emails and only process new ones."

---

### SCENE 7: Duplicate Prevention Demo (4:30 - 5:00)

**[Show terminal again]**

**Script:**
> "Let me demonstrate the duplicate prevention. I'll run the script again."

**What to show:**
- Terminal: `python src/main.py`
- Press Enter

**Script (while running):**
> "Notice that it finds the same emails, but this time it skips them because their IDs are already in the state file. No duplicates are created in the spreadsheet."

**What to show:**
- Terminal output showing:
  - "Found X emails"
  - "Skipped X emails (already processed)"
  - "Processed: 0 new emails"

**Script (continued):**
> "Perfect! The duplicate prevention is working as expected."

---

### SCENE 8: Gmail Verification (5:00 - 5:20)

**[Show Gmail inbox]**

**Script:**
> "Finally, let's check Gmail to confirm the emails were marked as read."

**What to show:**
- Open Gmail: rushirandive09@gmail.com
- Show inbox with emails marked as read
- Show the unread count (should be 0 or reduced)

**Script (continued):**
> "As you can see, all the processed emails have been marked as read automatically."

---

### SCENE 9: Conclusion (5:20 - 5:30)

**[Show yourself or project summary screen]**

**Script:**
> "To summarize, I've successfully built a Gmail-to-Sheets automation system that meets all requirements: OAuth 2.0 authentication, email fetching, data extraction, Google Sheets integration, duplicate prevention, and marking emails as read. The system has been tested with 300 real emails with a 100% success rate and zero duplicates. Thank you for watching!"

**What to show:**
- Summary slide with key achievements:
  - ✅ OAuth 2.0 Authentication
  - ✅ Gmail API Integration
  - ✅ Google Sheets Integration
  - ✅ Duplicate Prevention
  - ✅ 300 Emails Processed
  - ✅ 100% Success Rate
  - ✅ Zero Duplicates

---

## 🎥 Recording Tips

### Before Recording:

1. **Clean up your desktop**
   - Close unnecessary applications
   - Hide personal information
   - Use a clean background

2. **Prepare your environment**
   - Good lighting (if showing face)
   - Quiet room (no background noise)
   - Test microphone quality

3. **Test run**
   - Practice the script 2-3 times
   - Time yourself (aim for 3-5 minutes)
   - Ensure all applications work

4. **Prepare demo data**
   - Have some unread emails in Gmail
   - Clear processed_ids.json if needed
   - Ensure spreadsheet is accessible

### During Recording:

1. **Speak clearly and confidently**
   - Don't rush
   - Pause between sections
   - Emphasize key points

2. **Show, don't just tell**
   - Highlight important code sections
   - Use mouse cursor to guide attention
   - Zoom in on important details

3. **Handle errors gracefully**
   - If something goes wrong, pause and restart
   - Don't panic
   - Edit out mistakes later

### After Recording:

1. **Review the video**
   - Check audio quality
   - Verify all sections are clear
   - Ensure timing is good

2. **Edit if needed**
   - Cut out long pauses
   - Add title screens
   - Add annotations if helpful

3. **Export in good quality**
   - 720p or 1080p resolution
   - MP4 format (most compatible)
   - Keep file size reasonable (<100MB)

---

## 🛠️ Recording Tools

### Windows:
- **Xbox Game Bar** (Built-in)
  - Press Win + G
  - Click record button
  - Free and easy

- **OBS Studio** (Free)
  - Professional quality
  - More control
  - Download: https://obsproject.com/

### Mac:
- **QuickTime Player** (Built-in)
  - File → New Screen Recording
  - Simple and effective

- **OBS Studio** (Free)
  - Cross-platform
  - Professional features

### Online:
- **Loom** (Free tier available)
  - Easy to use
  - Automatic upload
  - Shareable links

---

## 📋 Pre-Recording Checklist

- [ ] Script reviewed and practiced
- [ ] Desktop cleaned up
- [ ] All applications ready
- [ ] Gmail has unread emails
- [ ] Spreadsheet is accessible
- [ ] Terminal is ready
- [ ] Code editor is open
- [ ] Microphone tested
- [ ] Recording software tested
- [ ] Timer ready (aim for 3-5 minutes)

---

## 🎬 Alternative: Screen Recording with Narration

If you're not comfortable speaking live:

1. **Record screen first** (no audio)
2. **Write detailed script**
3. **Record voiceover separately**
4. **Combine in video editor**

Or:

1. **Record screen with captions**
2. **Add text overlays explaining each step**
3. **Use background music (optional)**

---

## 📤 Video Submission

### File Format:
- **Format:** MP4 (H.264 codec)
- **Resolution:** 1280x720 (720p) or 1920x1080 (1080p)
- **Frame Rate:** 30 fps
- **Audio:** AAC, 128 kbps or higher
- **File Size:** Under 100MB (compress if needed)

### Upload Options:

1. **YouTube (Unlisted)**
   - Upload to YouTube
   - Set visibility to "Unlisted"
   - Share link in submission

2. **Google Drive**
   - Upload to Google Drive
   - Set sharing to "Anyone with link"
   - Share link in submission

3. **Loom**
   - Record directly on Loom
   - Get shareable link
   - Include in submission

4. **Direct Upload**
   - If submission portal allows
   - Upload MP4 file directly

---

## ✅ Video Quality Checklist

Before submitting, verify:

- [ ] Video is clear and readable
- [ ] Audio is clear (if included)
- [ ] All text is legible
- [ ] Duration is 3-5 minutes
- [ ] All key features demonstrated
- [ ] No personal information exposed
- [ ] File format is compatible
- [ ] Video plays correctly
- [ ] Link is accessible (if using link)

---

## 🎯 What Makes a Great Demo Video

### Do:
- ✅ Be confident and clear
- ✅ Show real functionality
- ✅ Highlight key features
- ✅ Demonstrate problem-solving
- ✅ Show results clearly
- ✅ Keep it concise

### Don't:
- ❌ Rush through sections
- ❌ Show errors without explanation
- ❌ Include irrelevant content
- ❌ Make it too long
- ❌ Use poor audio/video quality
- ❌ Forget to show results

---

## 💡 Pro Tips

1. **Start strong** - Hook viewers in first 10 seconds
2. **Show, don't tell** - Demonstrate functionality live
3. **Highlight challenges** - Mention 1-2 challenges you solved
4. **End with impact** - Show impressive statistics (300 emails, 100% success)
5. **Be professional** - But also show personality
6. **Practice** - Rehearse at least 2-3 times
7. **Time yourself** - Aim for 3-5 minutes, not longer
8. **Test everything** - Ensure demo works before recording

---

**Good luck with your video demo!**

If you can't record a video, the screenshots and documentation are sufficient. But a video adds a personal touch and demonstrates your communication skills.

---

**Last Updated:** January 14, 2026  
**Author:** Rushikesh Randive  
**Email:** rushirandive09@gmail.com
