#!/usr/bin/env python3
"""
Setup Verification Script for Gmail-to-Sheets
Checks if everything is configured correctly before submission.
"""

import os
import json
import sys
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_check(passed, message):
    """Print a check result."""
    symbol = "✅" if passed else "❌"
    print(f"{symbol} {message}")
    return passed

def check_file_exists(filepath, description):
    """Check if a file exists."""
    exists = os.path.exists(filepath)
    print_check(exists, f"{description}: {filepath}")
    return exists

def check_folder_structure():
    """Verify the folder structure is correct."""
    print_header("Checking Folder Structure")
    
    all_good = True
    
    # Check main folders
    all_good &= check_file_exists("src", "Source folder")
    all_good &= check_file_exists("credentials", "Credentials folder")
    
    # Check source files
    source_files = [
        "src/__init__.py",
        "src/main.py",
        "src/gmail_service.py",
        "src/sheets_service.py",
        "src/email_parser.py",
        "src/state_manager.py",
        "src/oauth_handler.py"
    ]
    
    for file in source_files:
        all_good &= check_file_exists(file, f"Source file")
    
    # Check config files
    config_files = [
        "config.py",
        "requirements.txt",
        ".gitignore",
        "README.md"
    ]
    
    for file in config_files:
        all_good &= check_file_exists(file, f"Config file")
    
    return all_good

def check_credentials():
    """Check if credentials are properly set up."""
    print_header("Checking Credentials")
    
    all_good = True
    
    # Check credentials.json
    creds_file = "credentials/credentials.json"
    if check_file_exists(creds_file, "OAuth credentials"):
        try:
            with open(creds_file, 'r') as f:
                creds = json.load(f)
                if 'installed' in creds or 'web' in creds:
                    print_check(True, "Credentials file format is valid")
                else:
                    print_check(False, "Credentials file format is invalid")
                    all_good = False
        except json.JSONDecodeError:
            print_check(False, "Credentials file is not valid JSON")
            all_good = False
    else:
        all_good = False
    
    # Check token.json (optional, created after first auth)
    token_file = "credentials/token.json"
    if os.path.exists(token_file):
        print_check(True, "OAuth token exists (already authenticated)")
    else:
        print_check(True, "OAuth token not found (will be created on first run)")
    
    return all_good

def check_configuration():
    """Check if config.py is properly configured."""
    print_header("Checking Configuration")
    
    all_good = True
    
    try:
        # Import config
        sys.path.insert(0, os.getcwd())
        import config
        
        # Check SPREADSHEET_ID
        if hasattr(config, 'SPREADSHEET_ID'):
            spreadsheet_id = config.SPREADSHEET_ID
            if spreadsheet_id and spreadsheet_id != "your-spreadsheet-id-here":
                print_check(True, f"Spreadsheet ID is set: {spreadsheet_id[:20]}...")
            else:
                print_check(False, "Spreadsheet ID is not configured")
                all_good = False
        else:
            print_check(False, "SPREADSHEET_ID not found in config.py")
            all_good = False
        
        # Check other config values
        required_configs = [
            'SHEET_NAME',
            'CREDENTIALS_FILE',
            'TOKEN_FILE',
            'SCOPES'
        ]
        
        for config_name in required_configs:
            if hasattr(config, config_name):
                print_check(True, f"{config_name} is configured")
            else:
                print_check(False, f"{config_name} is missing")
                all_good = False
        
    except ImportError as e:
        print_check(False, f"Cannot import config.py: {e}")
        all_good = False
    
    return all_good

def check_dependencies():
    """Check if required dependencies are installed."""
    print_header("Checking Dependencies")
    
    all_good = True
    
    required_packages = [
        'google.auth',
        'google.oauth2',
        'googleapiclient',
        'bs4'
    ]
    
    for package in required_packages:
        try:
            __import__(package)
            print_check(True, f"Package installed: {package}")
        except ImportError:
            print_check(False, f"Package missing: {package}")
            all_good = False
    
    if not all_good:
        print("\n💡 Install missing packages with:")
        print("   pip install -r requirements.txt")
    
    return all_good

def check_gitignore():
    """Check if .gitignore is properly configured."""
    print_header("Checking .gitignore")
    
    all_good = True
    
    if not os.path.exists('.gitignore'):
        print_check(False, ".gitignore file not found")
        return False
    
    with open('.gitignore', 'r') as f:
        gitignore_content = f.read()
    
    required_ignores = [
        'credentials.json',
        'token.json',
        '__pycache__',
        '*.pyc'
    ]
    
    for pattern in required_ignores:
        if pattern in gitignore_content:
            print_check(True, f"Ignoring: {pattern}")
        else:
            print_check(False, f"Not ignoring: {pattern}")
            all_good = False
    
    return all_good

def check_state_file():
    """Check if state file exists and is valid."""
    print_header("Checking State File")
    
    state_file = "processed_ids.json"
    
    if not os.path.exists(state_file):
        print_check(True, "State file not found (will be created on first run)")
        return True
    
    try:
        with open(state_file, 'r') as f:
            state = json.load(f)
        
        if 'processed_ids' in state and 'count' in state:
            count = state['count']
            print_check(True, f"State file is valid ({count} emails processed)")
            
            if count > 0:
                print(f"   📊 Total emails processed: {count}")
                print(f"   📝 Email IDs tracked: {len(state['processed_ids'])}")
        else:
            print_check(False, "State file format is invalid")
            return False
        
    except json.JSONDecodeError:
        print_check(False, "State file is not valid JSON")
        return False
    
    return True

def check_documentation():
    """Check if documentation is complete."""
    print_header("Checking Documentation")
    
    all_good = True
    
    # Check README.md
    if os.path.exists('README.md'):
        with open('README.md', 'r', encoding='utf-8') as f:
            readme_content = f.read()
        
        required_sections = [
            'Architecture',
            'OAuth',
            'State Persistence',
            'Duplicate Prevention',
            'Challenges Faced',
            'Setup Instructions'
        ]
        
        for section in required_sections:
            if section.lower() in readme_content.lower():
                print_check(True, f"README contains: {section}")
            else:
                print_check(False, f"README missing: {section}")
                all_good = False
    else:
        print_check(False, "README.md not found")
        all_good = False
    
    # Check other documentation
    doc_files = [
        'QUICK_CHECKLIST.md',
        'SUBMISSION_GUIDE.md',
        'TROUBLESHOOTING.md',
        'VIDEO_SCRIPT.md'
    ]
    
    for doc in doc_files:
        check_file_exists(doc, "Documentation")
    
    return all_good

def check_proof_materials():
    """Check if proof materials are ready."""
    print_header("Checking Proof Materials")
    
    # Check if proof folder exists
    if os.path.exists('proof'):
        print_check(True, "Proof folder exists")
        
        # List screenshots
        proof_files = os.listdir('proof')
        if proof_files:
            print(f"   📸 Found {len(proof_files)} files in proof folder:")
            for file in proof_files:
                print(f"      - {file}")
        else:
            print_check(False, "Proof folder is empty")
            print("\n💡 Add screenshots to proof/ folder:")
            print("   1. Project structure")
            print("   2. Google Sheets with data")
            print("   3. Terminal output")
            print("   4. State file content")
            print("   5. Gmail inbox")
    else:
        print_check(False, "Proof folder not found")
        print("\n💡 Create proof folder and add screenshots:")
        print("   mkdir proof")
        print("   # Add screenshots to proof/ folder")
    
    return True

def print_summary(results):
    """Print final summary."""
    print_header("Summary")
    
    all_passed = all(results.values())
    
    for check_name, passed in results.items():
        print_check(passed, check_name)
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 All checks passed! You're ready to submit!")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
    print("=" * 60)
    
    return all_passed

def main():
    """Run all checks."""
    print("\n" + "=" * 60)
    print("  Gmail-to-Sheets Setup Verification")
    print("  Checking if everything is ready for submission...")
    print("=" * 60)
    
    # Run all checks
    results = {
        "Folder Structure": check_folder_structure(),
        "Credentials": check_credentials(),
        "Configuration": check_configuration(),
        "Dependencies": check_dependencies(),
        ".gitignore": check_gitignore(),
        "State File": check_state_file(),
        "Documentation": check_documentation(),
        "Proof Materials": check_proof_materials()
    }
    
    # Print summary
    all_passed = print_summary(results)
    
    # Exit with appropriate code
    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()
