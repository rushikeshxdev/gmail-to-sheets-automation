"""
Configuration management for Gmail-to-Sheets automation system.

This module centralizes all configuration parameters and provides
default values with validation to ensure system reliability.

IMPORTANT: This is an example configuration file.
Copy this file to config.py and update with your actual values.
"""

import os
from typing import List, Optional


class Config:
    """
    Centralized configuration class for the Gmail-to-Sheets system.
    
    This class manages all configuration parameters including file paths,
    API scopes, and system settings with proper validation and defaults.
    """
    
    # Spreadsheet Configuration
    # Google Sheets ID for logging email data
    # Found in the URL: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit
    # REPLACE THIS WITH YOUR ACTUAL SPREADSHEET ID
    SPREADSHEET_ID: str = "YOUR_SPREADSHEET_ID_HERE"
    
    # File Paths
    CREDENTIALS_FILE: str = "credentials/credentials.json"
    TOKEN_FILE: str = "credentials/token.json"
    PROCESSED_IDS_FILE: str = "processed_ids.json"
    
    # Google API Scopes
    # These scopes allow the application to:
    # - Read, modify, and manage Gmail messages
    # - Read and write Google Sheets
    SCOPES: List[str] = [
        'https://www.googleapis.com/auth/gmail.modify',
        'https://www.googleapis.com/auth/spreadsheets'
    ]
    
    # OAuth Configuration
    OAUTH_REDIRECT_URI: str = 'http://localhost:8080'
    
    # API Configuration
    MAX_RETRIES: int = 3
    RETRY_DELAY: float = 1.0  # seconds
    REQUEST_TIMEOUT: int = 30  # seconds
    
    # Email Processing Configuration
    MAX_EMAILS_PER_RUN: int = 100
    
    # Logging Configuration
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    @classmethod
    def validate_config(cls) -> None:
        """
        Validate configuration parameters and raise descriptive errors
        for missing or invalid values.
        
        Raises:
            ValueError: If required configuration parameters are missing or invalid
            FileNotFoundError: If required files don't exist
        """
        errors = []
        
        # Check required spreadsheet ID
        if not cls.SPREADSHEET_ID or cls.SPREADSHEET_ID == "YOUR_SPREADSHEET_ID_HERE":
            errors.append(
                "SPREADSHEET_ID is required. Please set it in config.py to your "
                "Google Sheets ID (found in the sheet URL)"
            )
        
        # Check credentials file exists
        if not os.path.exists(cls.CREDENTIALS_FILE):
            errors.append(
                f"Credentials file not found at {cls.CREDENTIALS_FILE}. "
                "Please download your OAuth 2.0 credentials from Google Cloud Console "
                "and place them at this location."
            )
        
        # Validate credentials directory exists
        credentials_dir = os.path.dirname(cls.CREDENTIALS_FILE)
        if not os.path.exists(credentials_dir):
            errors.append(
                f"Credentials directory {credentials_dir} does not exist. "
                "Please create it and place your credentials.json file there."
            )
        
        # Validate scopes
        if not cls.SCOPES or len(cls.SCOPES) == 0:
            errors.append("At least one OAuth scope must be configured")
        
        # Validate numeric parameters
        if cls.MAX_RETRIES < 0:
            errors.append("MAX_RETRIES must be non-negative")
        
        if cls.RETRY_DELAY < 0:
            errors.append("RETRY_DELAY must be non-negative")
        
        if cls.REQUEST_TIMEOUT <= 0:
            errors.append("REQUEST_TIMEOUT must be positive")
        
        if cls.MAX_EMAILS_PER_RUN <= 0:
            errors.append("MAX_EMAILS_PER_RUN must be positive")
        
        # If there are validation errors, raise them
        if errors:
            error_message = "Configuration validation failed:\n" + "\n".join(f"- {error}" for error in errors)
            raise ValueError(error_message)
    
    @classmethod
    def get_credentials_path(cls) -> str:
        """Get the absolute path to the credentials file."""
        return os.path.abspath(cls.CREDENTIALS_FILE)
    
    @classmethod
    def get_token_path(cls) -> str:
        """Get the absolute path to the token file."""
        return os.path.abspath(cls.TOKEN_FILE)
    
    @classmethod
    def get_processed_ids_path(cls) -> str:
        """Get the absolute path to the processed IDs file."""
        return os.path.abspath(cls.PROCESSED_IDS_FILE)
    
    @classmethod
    def setup_instructions(cls) -> str:
        """
        Return detailed setup instructions for first-time users.
        
        Returns:
            str: Formatted setup instructions
        """
        return f"""
Gmail-to-Sheets Setup Instructions:

1. Google Cloud Console Setup:
   - Go to https://console.cloud.google.com/
   - Create a new project or select an existing one
   - Enable the Gmail API and Google Sheets API
   - Go to "Credentials" and create OAuth 2.0 Client ID
   - Download the credentials JSON file

2. File Setup:
   - Place the downloaded credentials file at: {cls.CREDENTIALS_FILE}
   - Copy config.example.py to config.py
   - Set your Google Sheets ID in config.py (SPREADSHEET_ID)
   - The Sheets ID is found in your sheet URL after '/d/'

3. Google Sheets Setup:
   - Create a Google Sheet or use an existing one
   - Note the Sheet ID from the URL
   - Ensure the sheet has headers: From, Subject, Date, Content

4. Run the application:
   - First run will open a browser for OAuth consent
   - Subsequent runs will use stored tokens

For more details, see the README.md file.
        """.strip()


# Convenience function for external modules
def get_config() -> Config:
    """
    Get the configuration instance with validation.
    
    Returns:
        Config: Validated configuration instance
        
    Raises:
        ValueError: If configuration validation fails
    """
    Config.validate_config()
    return Config


# Module-level variables for backward compatibility and easy access
SPREADSHEET_ID = Config.SPREADSHEET_ID
SHEET_NAME = "Gmail-Automation-Logs"
CREDENTIALS_FILE = Config.CREDENTIALS_FILE
TOKEN_FILE = Config.TOKEN_FILE
SCOPES = Config.SCOPES
PROCESSED_IDS_FILE = Config.PROCESSED_IDS_FILE
MAX_EMAILS_PER_RUN = Config.MAX_EMAILS_PER_RUN
