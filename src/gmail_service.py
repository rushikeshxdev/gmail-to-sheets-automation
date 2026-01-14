"""
Gmail Service module for Gmail-to-Sheets automation system.

This module handles Gmail API authentication, email fetching,
and email status management (marking as read).
"""

import logging
import time
from typing import List, Dict, Optional, Any
from googleapiclient.errors import HttpError

# Import OAuth handler
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.oauth_handler import OAuthHandler
from config import Config


class GmailService:
    """
    Gmail API service for fetching and managing emails.
    
    This class provides methods to:
    - Fetch unread emails from inbox
    - Get detailed email information
    - Mark emails as read
    - Handle API errors and rate limiting
    """
    
    def __init__(self):
        """Initialize the Gmail service with OAuth authentication."""
        self.oauth_handler = OAuthHandler()
        self.service = None
        self.config = Config
        self.logger = logging.getLogger(__name__)
        
        # Set up logging
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
        
        # Initialize the service
        self._initialize_service()
    
    def _initialize_service(self) -> None:
        """
        Initialize the Gmail API service.
        
        Raises:
            ValueError: If service initialization fails
        """
        try:
            self.logger.info("Initializing Gmail service")
            self.service = self.oauth_handler.create_gmail_service()
            self.logger.info("Gmail service initialized successfully")
        except Exception as e:
            error_msg = f"Failed to initialize Gmail service: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def get_unread_emails(self, max_results: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Fetch unread emails from the inbox.
        
        This method retrieves only unread emails from the inbox folder,
        implementing the filtering requirements from the specification.
        
        Args:
            max_results: Maximum number of emails to fetch (default: from config)
            
        Returns:
            List of email message dictionaries with full details
            
        Raises:
            ValueError: If fetching emails fails
        """
        try:
            if max_results is None:
                max_results = self.config.MAX_EMAILS_PER_RUN
            
            self.logger.info(f"Fetching unread emails (max: {max_results})")
            
            # Query for unread emails in inbox
            query = "in:inbox is:unread"
            
            # Call Gmail API to list messages
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                self.logger.info("No unread emails found")
                return []
            
            self.logger.info(f"Found {len(messages)} unread email(s)")
            
            # Fetch full details for each message
            detailed_messages = []
            for message in messages:
                try:
                    detailed_message = self.get_message_details(message['id'])
                    if detailed_message:
                        detailed_messages.append(detailed_message)
                except Exception as e:
                    self.logger.warning(f"Failed to fetch details for message {message['id']}: {e}")
                    continue
            
            self.logger.info(f"Successfully fetched {len(detailed_messages)} email(s) with details")
            return detailed_messages
            
        except HttpError as e:
            if e.resp.status == 429:
                self.logger.warning("Rate limit exceeded, waiting before retry")
                time.sleep(self.config.RETRY_DELAY)
                return self.get_unread_emails(max_results)
            else:
                error_msg = f"HTTP error fetching emails: {e}"
                self.logger.error(error_msg)
                raise ValueError(error_msg)
        except Exception as e:
            error_msg = f"Failed to fetch unread emails: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def get_message_details(self, message_id: str) -> Optional[Dict[str, Any]]:
        """
        Get detailed information for a specific email message.
        
        Args:
            message_id: The Gmail message ID
            
        Returns:
            Dictionary containing message details including headers and payload
            
        Raises:
            ValueError: If fetching message details fails
        """
        try:
            self.logger.debug(f"Fetching details for message: {message_id}")
            
            # Fetch the full message
            message = self.service.users().messages().get(
                userId='me',
                id=message_id,
                format='full'
            ).execute()
            
            return message
            
        except HttpError as e:
            if e.resp.status == 429:
                self.logger.warning("Rate limit exceeded, waiting before retry")
                time.sleep(self.config.RETRY_DELAY)
                return self.get_message_details(message_id)
            else:
                error_msg = f"HTTP error fetching message {message_id}: {e}"
                self.logger.error(error_msg)
                raise ValueError(error_msg)
        except Exception as e:
            error_msg = f"Failed to fetch message details for {message_id}: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def mark_as_read(self, message_id: str) -> bool:
        """
        Mark an email as read by removing the UNREAD label.
        
        Args:
            message_id: The Gmail message ID to mark as read
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.debug(f"Marking message as read: {message_id}")
            
            # Remove the UNREAD label
            self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            
            self.logger.info(f"Successfully marked message {message_id} as read")
            return True
            
        except HttpError as e:
            if e.resp.status == 429:
                self.logger.warning("Rate limit exceeded, waiting before retry")
                time.sleep(self.config.RETRY_DELAY)
                return self.mark_as_read(message_id)
            else:
                self.logger.error(f"HTTP error marking message {message_id} as read: {e}")
                return False
        except Exception as e:
            self.logger.error(f"Failed to mark message {message_id} as read: {e}")
            return False
    
    def get_user_profile(self) -> Optional[Dict[str, Any]]:
        """
        Get the authenticated user's Gmail profile information.
        
        Returns:
            Dictionary containing user profile information
        """
        try:
            profile = self.service.users().getProfile(userId='me').execute()
            return profile
        except Exception as e:
            self.logger.error(f"Failed to get user profile: {e}")
            return None
    
    def verify_inbox_access(self) -> bool:
        """
        Verify that the service can access the inbox.
        
        Returns:
            True if inbox is accessible, False otherwise
        """
        try:
            # Try to list labels to verify access
            results = self.service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            
            # Check if INBOX label exists
            inbox_exists = any(label.get('name') == 'INBOX' for label in labels)
            
            if inbox_exists:
                self.logger.info("Inbox access verified")
                return True
            else:
                self.logger.warning("INBOX label not found")
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to verify inbox access: {e}")
            return False
    
    def get_email_count(self) -> Dict[str, int]:
        """
        Get email statistics for the authenticated user.
        
        Returns:
            Dictionary with email counts (total, unread, etc.)
        """
        try:
            profile = self.get_user_profile()
            if profile:
                return {
                    'total_messages': profile.get('messagesTotal', 0),
                    'total_threads': profile.get('threadsTotal', 0),
                    'email_address': profile.get('emailAddress', 'Unknown')
                }
            return {}
        except Exception as e:
            self.logger.error(f"Failed to get email count: {e}")
            return {}


# Convenience function for external modules
def get_gmail_service() -> GmailService:
    """
    Get a configured Gmail service instance.
    
    Returns:
        GmailService: Configured Gmail service
    """
    return GmailService()