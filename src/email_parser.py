"""
Email Parser module for Gmail-to-Sheets automation system.

This module extracts structured data from Gmail message objects,
including sender, subject, date, and content extraction with
HTML to plain text conversion.
"""

import base64
import logging
import re
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime
from email.utils import parsedate_to_datetime
from bs4 import BeautifulSoup

# Import configuration
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config


@dataclass
class EmailData:
    """
    Structured email data for spreadsheet insertion.
    
    This dataclass represents the extracted email information
    that will be logged to the Google Sheet.
    """
    message_id: str
    sender: str
    subject: str
    date: str
    content: str
    
    def to_spreadsheet_row(self) -> List[str]:
        """
        Convert email data to spreadsheet row format.
        
        Returns:
            List of strings in order: [From, Subject, Date, Content]
        """
        return [self.sender, self.subject, self.date, self.content]
    
    def __str__(self) -> str:
        """String representation of email data."""
        return f"Email from {self.sender}: {self.subject} ({self.date})"


class EmailParser:
    """
    Parser for extracting structured data from Gmail messages.
    
    This class handles:
    - Header extraction (From, Subject, Date)
    - Content extraction from message payload
    - HTML to plain text conversion
    - Encoding and special character handling
    """
    
    def __init__(self):
        """Initialize the email parser."""
        self.config = Config
        self.logger = logging.getLogger(__name__)
        
        # Set up logging
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
    
    def parse_email(self, message: Dict[str, Any]) -> Optional[EmailData]:
        """
        Parse a Gmail message into structured EmailData.
        
        Args:
            message: Gmail API message dictionary
            
        Returns:
            EmailData object with extracted information, or None if parsing fails
        """
        try:
            message_id = message.get('id', 'unknown')
            self.logger.debug(f"Parsing email: {message_id}")
            
            # Extract headers
            headers = message.get('payload', {}).get('headers', [])
            
            sender = self.extract_sender(headers)
            subject = self.extract_subject(headers)
            date = self.extract_date(headers)
            
            # Extract content
            payload = message.get('payload', {})
            content = self.extract_plain_text_content(payload)
            
            # Create EmailData object
            email_data = EmailData(
                message_id=message_id,
                sender=sender,
                subject=subject,
                date=date,
                content=content
            )
            
            self.logger.debug(f"Successfully parsed email: {email_data}")
            return email_data
            
        except Exception as e:
            self.logger.error(f"Failed to parse email {message.get('id', 'unknown')}: {e}")
            return None
    
    def extract_sender(self, headers: List[Dict[str, str]]) -> str:
        """
        Extract sender email address from message headers.
        
        Args:
            headers: List of header dictionaries
            
        Returns:
            Sender email address or 'Unknown Sender'
        """
        try:
            for header in headers:
                if header.get('name', '').lower() == 'from':
                    from_value = header.get('value', '')
                    
                    # Extract email from "Name <email@example.com>" format
                    email_match = re.search(r'<(.+?)>', from_value)
                    if email_match:
                        return email_match.group(1)
                    
                    # If no angle brackets, return the whole value
                    return from_value.strip()
            
            self.logger.warning("From header not found")
            return "Unknown Sender"
            
        except Exception as e:
            self.logger.error(f"Failed to extract sender: {e}")
            return "Unknown Sender"
    
    def extract_subject(self, headers: List[Dict[str, str]]) -> str:
        """
        Extract subject line from message headers.
        
        Args:
            headers: List of header dictionaries
            
        Returns:
            Email subject or '(No Subject)'
        """
        try:
            for header in headers:
                if header.get('name', '').lower() == 'subject':
                    subject = header.get('value', '').strip()
                    return subject if subject else "(No Subject)"
            
            self.logger.warning("Subject header not found")
            return "(No Subject)"
            
        except Exception as e:
            self.logger.error(f"Failed to extract subject: {e}")
            return "(No Subject)"
    
    def extract_date(self, headers: List[Dict[str, str]]) -> str:
        """
        Extract and format date from message headers.
        
        Args:
            headers: List of header dictionaries
            
        Returns:
            Formatted date string (YYYY-MM-DD HH:MM:SS)
        """
        try:
            for header in headers:
                if header.get('name', '').lower() == 'date':
                    date_str = header.get('value', '')
                    
                    try:
                        # Parse the date string
                        dt = parsedate_to_datetime(date_str)
                        # Format as readable string
                        return dt.strftime('%Y-%m-%d %H:%M:%S')
                    except Exception as e:
                        self.logger.warning(f"Failed to parse date '{date_str}': {e}")
                        return date_str
            
            self.logger.warning("Date header not found")
            return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
        except Exception as e:
            self.logger.error(f"Failed to extract date: {e}")
            return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def extract_plain_text_content(self, payload: Dict[str, Any]) -> str:
        """
        Extract plain text content from message payload.
        
        This method handles:
        - Plain text parts
        - HTML parts (converted to plain text)
        - Multipart messages
        - Base64 encoded content
        
        Args:
            payload: Gmail message payload dictionary
            
        Returns:
            Plain text content
        """
        try:
            # Check if payload has body data directly
            if 'body' in payload and 'data' in payload['body']:
                data = payload['body']['data']
                mime_type = payload.get('mimeType', '')
                
                # Decode the content
                decoded_content = self._decode_base64(data)
                
                # Convert HTML to plain text if needed
                if 'html' in mime_type.lower():
                    return self._html_to_plain_text(decoded_content)
                else:
                    return decoded_content
            
            # Handle multipart messages
            if 'parts' in payload:
                return self._extract_from_parts(payload['parts'])
            
            self.logger.warning("No content found in payload")
            return "(No content)"
            
        except Exception as e:
            self.logger.error(f"Failed to extract content: {e}")
            return "(Content extraction failed)"
    
    def _extract_from_parts(self, parts: List[Dict[str, Any]]) -> str:
        """
        Extract content from multipart message parts.
        
        Args:
            parts: List of message parts
            
        Returns:
            Extracted plain text content
        """
        try:
            # Try to find plain text part first
            for part in parts:
                mime_type = part.get('mimeType', '')
                
                if mime_type == 'text/plain':
                    if 'body' in part and 'data' in part['body']:
                        return self._decode_base64(part['body']['data'])
                
                # Recursively check nested parts
                if 'parts' in part:
                    content = self._extract_from_parts(part['parts'])
                    if content and content != "(No content)":
                        return content
            
            # If no plain text found, try HTML parts
            for part in parts:
                mime_type = part.get('mimeType', '')
                
                if 'html' in mime_type.lower():
                    if 'body' in part and 'data' in part['body']:
                        html_content = self._decode_base64(part['body']['data'])
                        return self._html_to_plain_text(html_content)
                
                # Recursively check nested parts for HTML
                if 'parts' in part:
                    content = self._extract_from_parts(part['parts'])
                    if content and content != "(No content)":
                        return content
            
            return "(No content)"
            
        except Exception as e:
            self.logger.error(f"Failed to extract from parts: {e}")
            return "(Content extraction failed)"
    
    def _decode_base64(self, data: str) -> str:
        """
        Decode base64 encoded content.
        
        Args:
            data: Base64 encoded string
            
        Returns:
            Decoded string
        """
        try:
            # Gmail uses URL-safe base64 encoding
            decoded_bytes = base64.urlsafe_b64decode(data)
            
            # Try UTF-8 first, fall back to latin-1
            try:
                return decoded_bytes.decode('utf-8')
            except UnicodeDecodeError:
                return decoded_bytes.decode('latin-1', errors='replace')
                
        except Exception as e:
            self.logger.error(f"Failed to decode base64: {e}")
            return "(Decoding failed)"
    
    def _html_to_plain_text(self, html_content: str) -> str:
        """
        Convert HTML content to plain text.
        
        Args:
            html_content: HTML string
            
        Returns:
            Plain text string
        """
        try:
            # Use BeautifulSoup to parse HTML
            soup = BeautifulSoup(html_content, 'lxml')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Clean up whitespace
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text
            
        except Exception as e:
            self.logger.error(f"Failed to convert HTML to plain text: {e}")
            # Fallback: strip HTML tags with regex
            return re.sub(r'<[^>]+>', '', html_content)
    
    def sanitize_for_spreadsheet(self, text: str, max_length: int = 50000) -> str:
        """
        Sanitize text for spreadsheet compatibility.
        
        Args:
            text: Text to sanitize
            max_length: Maximum length for spreadsheet cell
            
        Returns:
            Sanitized text
        """
        try:
            # Remove null characters
            text = text.replace('\x00', '')
            
            # Limit length (Google Sheets has a 50,000 character limit per cell)
            if len(text) > max_length:
                text = text[:max_length] + "... (truncated)"
            
            return text
            
        except Exception as e:
            self.logger.error(f"Failed to sanitize text: {e}")
            return text


# Convenience function for external modules
def get_email_parser() -> EmailParser:
    """
    Get a configured email parser instance.
    
    Returns:
        EmailParser: Configured email parser
    """
    return EmailParser()