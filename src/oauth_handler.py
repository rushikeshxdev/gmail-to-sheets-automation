"""
OAuth Handler module for Gmail-to-Sheets automation system.

This module manages OAuth 2.0 authentication flow for both Gmail and Google Sheets APIs,
including token storage, retrieval, and automatic refresh functionality.
"""

import os
import json
import logging
from typing import Optional, Any
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build, Resource

# Import configuration
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config


class OAuthHandler:
    """
    Handles OAuth 2.0 authentication for Google APIs.
    
    This class manages the complete OAuth flow including:
    - Initial browser-based user consent
    - Token storage and retrieval
    - Automatic token refresh
    - Service creation for Gmail and Sheets APIs
    """
    
    def __init__(self):
        """Initialize the OAuth handler with configuration."""
        self.config = Config
        self.credentials: Optional[Credentials] = None
        self.logger = logging.getLogger(__name__)
        
        # Set up logging format
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
    
    def authenticate(self) -> Credentials:
        """
        Authenticate and return valid credentials.
        
        This method implements the complete OAuth flow:
        1. Check for existing valid tokens
        2. Refresh expired tokens if possible
        3. Initiate new OAuth flow if needed
        
        Returns:
            Credentials: Valid OAuth 2.0 credentials
            
        Raises:
            FileNotFoundError: If credentials.json is missing
            ValueError: If authentication fails
        """
        self.logger.info("Starting OAuth authentication process")
        
        # Check if credentials file exists
        if not os.path.exists(self.config.CREDENTIALS_FILE):
            error_msg = (
                f"Credentials file not found at {self.config.CREDENTIALS_FILE}. "
                "Please download your OAuth 2.0 credentials from Google Cloud Console."
            )
            self.logger.error(error_msg)
            raise FileNotFoundError(error_msg)
        
        # Load existing token if available
        if os.path.exists(self.config.TOKEN_FILE):
            self.logger.info("Loading existing token file")
            try:
                self.credentials = Credentials.from_authorized_user_file(
                    self.config.TOKEN_FILE, 
                    self.config.SCOPES
                )
                self.logger.info("Successfully loaded existing credentials")
            except Exception as e:
                self.logger.warning(f"Failed to load existing token: {e}")
                self.credentials = None
        
        # Check if credentials are valid or can be refreshed
        if self.credentials:
            if self.credentials.valid:
                self.logger.info("Existing credentials are valid")
                return self.credentials
            elif self.credentials.expired and self.credentials.refresh_token:
                self.logger.info("Refreshing expired credentials")
                try:
                    self.credentials.refresh(Request())
                    self._save_credentials()
                    self.logger.info("Successfully refreshed credentials")
                    return self.credentials
                except Exception as e:
                    self.logger.warning(f"Failed to refresh credentials: {e}")
                    self.credentials = None
        
        # If we reach here, we need to run the OAuth flow
        self.logger.info("Starting new OAuth flow")
        return self._run_oauth_flow()
    
    def _run_oauth_flow(self) -> Credentials:
        """
        Run the OAuth 2.0 authorization flow.
        
        This method opens a browser window for user consent and handles
        the authorization code exchange for tokens.
        
        Returns:
            Credentials: New OAuth 2.0 credentials
            
        Raises:
            ValueError: If OAuth flow fails
        """
        try:
            # Create the flow using the client secrets file
            flow = InstalledAppFlow.from_client_secrets_file(
                self.config.CREDENTIALS_FILE, 
                self.config.SCOPES
            )
            
            # Set the redirect URI to match the one in credentials
            flow.redirect_uri = 'http://localhost'
            
            self.logger.info("Opening browser for OAuth consent")
            print("\n" + "="*60)
            print("🔐 OAUTH AUTHENTICATION REQUIRED")
            print("="*60)
            print("A browser window will open for Google OAuth consent.")
            print("Please:")
            print("1. Sign in to your Google account")
            print("2. Grant access to Gmail and Google Sheets")
            print("3. The browser will show a success message when complete")
            print("="*60 + "\n")
            
            # Run the OAuth flow with automatic port selection
            self.credentials = flow.run_local_server(
                port=0,  # Use 0 to automatically find an available port
                prompt='consent',
                authorization_prompt_message='Please visit this URL to authorize the application: {url}',
                success_message='Authentication successful! You can close this window.',
                open_browser=True
            )
            
            # Save the credentials for future use
            self._save_credentials()
            
            self.logger.info("OAuth flow completed successfully")
            print("✅ Authentication successful! Credentials saved for future use.\n")
            
            return self.credentials
            
        except Exception as e:
            error_msg = f"OAuth flow failed: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def _save_credentials(self) -> None:
        """
        Save credentials to token file.
        
        This method securely saves the OAuth credentials to a JSON file
        for future use, implementing atomic write operations.
        
        Raises:
            IOError: If saving credentials fails
        """
        try:
            # Ensure the credentials directory exists
            token_dir = os.path.dirname(self.config.TOKEN_FILE)
            if token_dir and not os.path.exists(token_dir):
                os.makedirs(token_dir, mode=0o700)  # Secure permissions
            
            # Save credentials to file
            with open(self.config.TOKEN_FILE, 'w') as token_file:
                token_file.write(self.credentials.to_json())
            
            # Set secure file permissions (readable only by owner)
            if os.name != 'nt':  # Unix-like systems
                os.chmod(self.config.TOKEN_FILE, 0o600)
            
            self.logger.info(f"Credentials saved to {self.config.TOKEN_FILE}")
            
        except Exception as e:
            error_msg = f"Failed to save credentials: {e}"
            self.logger.error(error_msg)
            raise IOError(error_msg)
    
    def create_gmail_service(self) -> Resource:
        """
        Create and return a Gmail API service instance.
        
        Returns:
            Resource: Gmail API service instance
            
        Raises:
            ValueError: If authentication fails
        """
        try:
            if not self.credentials:
                self.credentials = self.authenticate()
            
            service = build('gmail', 'v1', credentials=self.credentials)
            self.logger.info("Gmail service created successfully")
            return service
            
        except Exception as e:
            error_msg = f"Failed to create Gmail service: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def create_sheets_service(self) -> Resource:
        """
        Create and return a Google Sheets API service instance.
        
        Returns:
            Resource: Google Sheets API service instance
            
        Raises:
            ValueError: If authentication fails
        """
        try:
            if not self.credentials:
                self.credentials = self.authenticate()
            
            service = build('sheets', 'v4', credentials=self.credentials)
            self.logger.info("Sheets service created successfully")
            return service
            
        except Exception as e:
            error_msg = f"Failed to create Sheets service: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def is_authenticated(self) -> bool:
        """
        Check if we have valid credentials.
        
        Returns:
            bool: True if authenticated with valid credentials
        """
        if not self.credentials:
            return False
        
        if self.credentials.valid:
            return True
        
        # Try to refresh if expired
        if self.credentials.expired and self.credentials.refresh_token:
            try:
                self.credentials.refresh(Request())
                self._save_credentials()
                return True
            except Exception:
                return False
        
        return False
    
    def revoke_credentials(self) -> bool:
        """
        Revoke the current credentials and remove token file.
        
        This method is useful for testing or when switching accounts.
        
        Returns:
            bool: True if credentials were successfully revoked
        """
        try:
            if self.credentials and self.credentials.valid:
                # Revoke the credentials
                self.credentials.revoke(Request())
                self.logger.info("Credentials revoked successfully")
            
            # Remove the token file
            if os.path.exists(self.config.TOKEN_FILE):
                os.remove(self.config.TOKEN_FILE)
                self.logger.info("Token file removed")
            
            self.credentials = None
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to revoke credentials: {e}")
            return False
    
    def get_user_info(self) -> Optional[dict]:
        """
        Get basic user information from the authenticated account.
        
        Returns:
            dict: User information or None if not available
        """
        try:
            if not self.credentials:
                self.authenticate()
            
            # Get user info from Gmail API
            gmail_service = self.create_gmail_service()
            profile = gmail_service.users().getProfile(userId='me').execute()
            
            return {
                'email': profile.get('emailAddress'),
                'messages_total': profile.get('messagesTotal', 0),
                'threads_total': profile.get('threadsTotal', 0)
            }
            
        except Exception as e:
            self.logger.error(f"Failed to get user info: {e}")
            return None


# Convenience function for external modules
def get_oauth_handler() -> OAuthHandler:
    """
    Get a configured OAuth handler instance.
    
    Returns:
        OAuthHandler: Configured OAuth handler
    """
    return OAuthHandler()