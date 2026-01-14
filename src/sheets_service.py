"""
Google Sheets Service module for Gmail-to-Sheets automation system.

This module handles Google Sheets API authentication and data appending
operations for logging email data.
"""

import logging
import time
from typing import List, Optional, Any, Dict
from googleapiclient.errors import HttpError

# Import OAuth handler
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.oauth_handler import OAuthHandler
from config import Config


class SheetsService:
    """
    Google Sheets API service for appending email data.
    
    This class provides methods to:
    - Append rows to Google Sheets
    - Validate spreadsheet access
    - Handle API errors and rate limiting
    """
    
    def __init__(self, spreadsheet_id: Optional[str] = None):
        """
        Initialize the Sheets service with OAuth authentication.
        
        Args:
            spreadsheet_id: Google Sheets ID (defaults to config value)
        """
        self.oauth_handler = OAuthHandler()
        self.service = None
        self.config = Config
        self.spreadsheet_id = spreadsheet_id or self.config.SPREADSHEET_ID
        self.logger = logging.getLogger(__name__)
        
        # Set up logging
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
        
        # Validate spreadsheet ID
        if not self.spreadsheet_id:
            raise ValueError("Spreadsheet ID is required. Set it in config.py or pass it to the constructor.")
        
        # Initialize the service
        self._initialize_service()
    
    def _initialize_service(self) -> None:
        """
        Initialize the Google Sheets API service.
        
        Raises:
            ValueError: If service initialization fails
        """
        try:
            self.logger.info("Initializing Sheets service")
            self.service = self.oauth_handler.create_sheets_service()
            self.logger.info("Sheets service initialized successfully")
        except Exception as e:
            error_msg = f"Failed to initialize Sheets service: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def append_row(self, values: List[str], sheet_name: str = "Sheet1") -> bool:
        """
        Append a row of data to the spreadsheet.
        
        Args:
            values: List of values to append (From, Subject, Date, Content)
            sheet_name: Name of the sheet tab (default: "Sheet1")
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info(f"Appending row to spreadsheet: {self.spreadsheet_id}")
            
            # Define the range (A:D means columns A through D)
            range_name = f"{sheet_name}!A:D"
            
            # Prepare the request body
            body = {
                'values': [values]
            }
            
            # Execute the append request
            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.spreadsheet_id,
                range=range_name,
                valueInputOption='USER_ENTERED',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            updates = result.get('updates', {})
            updated_cells = updates.get('updatedCells', 0)
            
            self.logger.info(f"Successfully appended row ({updated_cells} cells updated)")
            return True
            
        except HttpError as e:
            if e.resp.status == 429:
                self.logger.warning("Rate limit exceeded, waiting before retry")
                time.sleep(self.config.RETRY_DELAY)
                return self.append_row(values, sheet_name)
            elif e.resp.status == 404:
                self.logger.error(f"Spreadsheet not found: {self.spreadsheet_id}")
                return False
            elif e.resp.status == 403:
                self.logger.error(f"Permission denied for spreadsheet: {self.spreadsheet_id}")
                return False
            else:
                self.logger.error(f"HTTP error appending row: {e}")
                return False
        except Exception as e:
            self.logger.error(f"Failed to append row: {e}")
            return False
    
    def validate_spreadsheet_access(self) -> bool:
        """
        Validate that the spreadsheet is accessible.
        
        Returns:
            True if spreadsheet is accessible, False otherwise
        """
        try:
            self.logger.info(f"Validating access to spreadsheet: {self.spreadsheet_id}")
            
            # Try to get spreadsheet metadata
            spreadsheet = self.service.spreadsheets().get(
                spreadsheetId=self.spreadsheet_id
            ).execute()
            
            title = spreadsheet.get('properties', {}).get('title', 'Unknown')
            self.logger.info(f"Successfully accessed spreadsheet: {title}")
            return True
            
        except HttpError as e:
            if e.resp.status == 404:
                self.logger.error(f"Spreadsheet not found: {self.spreadsheet_id}")
            elif e.resp.status == 403:
                self.logger.error(f"Permission denied for spreadsheet: {self.spreadsheet_id}")
            else:
                self.logger.error(f"HTTP error validating spreadsheet: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Failed to validate spreadsheet access: {e}")
            return False
    
    def get_spreadsheet_info(self) -> Optional[Dict[str, Any]]:
        """
        Get information about the spreadsheet.
        
        Returns:
            Dictionary with spreadsheet information or None if failed
        """
        try:
            spreadsheet = self.service.spreadsheets().get(
                spreadsheetId=self.spreadsheet_id
            ).execute()
            
            return {
                'title': spreadsheet.get('properties', {}).get('title', 'Unknown'),
                'sheets': [sheet.get('properties', {}).get('title', 'Unknown') 
                          for sheet in spreadsheet.get('sheets', [])],
                'spreadsheet_id': self.spreadsheet_id
            }
        except Exception as e:
            self.logger.error(f"Failed to get spreadsheet info: {e}")
            return None
    
    def ensure_headers(self, headers: List[str] = None, sheet_name: str = "Sheet1") -> bool:
        """
        Ensure the spreadsheet has proper headers.
        
        Args:
            headers: List of header values (default: ["From", "Subject", "Date", "Content"])
            sheet_name: Name of the sheet tab
            
        Returns:
            True if headers exist or were added successfully
        """
        try:
            if headers is None:
                headers = ["From", "Subject", "Date", "Content"]
            
            # Check if first row exists
            range_name = f"{sheet_name}!A1:D1"
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            
            # If first row is empty or doesn't match headers, add them
            if not values or values[0] != headers:
                self.logger.info("Adding headers to spreadsheet")
                body = {'values': [headers]}
                
                self.service.spreadsheets().values().update(
                    spreadsheetId=self.spreadsheet_id,
                    range=range_name,
                    valueInputOption='USER_ENTERED',
                    body=body
                ).execute()
                
                self.logger.info("Headers added successfully")
            else:
                self.logger.info("Headers already exist")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to ensure headers: {e}")
            return False
    
    def get_row_count(self, sheet_name: str = "Sheet1") -> int:
        """
        Get the number of rows in the spreadsheet.
        
        Args:
            sheet_name: Name of the sheet tab
            
        Returns:
            Number of rows (0 if failed)
        """
        try:
            range_name = f"{sheet_name}!A:A"
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            return len(values)
            
        except Exception as e:
            self.logger.error(f"Failed to get row count: {e}")
            return 0


# Convenience function for external modules
def get_sheets_service(spreadsheet_id: Optional[str] = None) -> SheetsService:
    """
    Get a configured Sheets service instance.
    
    Args:
        spreadsheet_id: Google Sheets ID (optional)
        
    Returns:
        SheetsService: Configured Sheets service
    """
    return SheetsService(spreadsheet_id)