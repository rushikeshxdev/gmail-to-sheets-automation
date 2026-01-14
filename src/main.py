"""
Main orchestrator for Gmail-to-Sheets automation system.

This module coordinates the entire email processing workflow,
integrating all components and handling high-level error management.
"""

import logging
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gmail_service import GmailService
from sheets_service import SheetsService
from email_parser import EmailParser
from state_manager import StateManager
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config


class GmailToSheetsOrchestrator:
    """
    Main orchestrator for the Gmail-to-Sheets automation system.
    
    This class coordinates:
    - Fetching unread emails from Gmail
    - Parsing email data
    - Checking for duplicates
    - Appending to Google Sheets
    - Marking emails as read
    - State management
    """
    
    def __init__(self):
        """Initialize the orchestrator with all required services."""
        self.config = Config
        self.logger = logging.getLogger(__name__)
        
        # Set up logging
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
        
        self.logger.info("=" * 60)
        self.logger.info("Gmail-to-Sheets Automation System Starting")
        self.logger.info("=" * 60)
        
        # Initialize services
        try:
            self.logger.info("Initializing services...")
            self.gmail = GmailService()
            self.sheets = SheetsService()
            self.parser = EmailParser()
            self.state = StateManager()
            self.logger.info("All services initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize services: {e}")
            raise
    
    def run(self) -> dict:
        """
        Run the complete email processing workflow.
        
        Returns:
            Dictionary with processing statistics
        """
        stats = {
            'fetched': 0,
            'processed': 0,
            'skipped': 0,
            'failed': 0,
            'marked_read': 0
        }
        
        try:
            # Validate configuration
            self.logger.info("Validating configuration...")
            self.config.validate_config()
            
            # Validate spreadsheet access
            self.logger.info("Validating spreadsheet access...")
            if not self.sheets.validate_spreadsheet_access():
                raise ValueError("Cannot access spreadsheet. Check permissions.")
            
            # Ensure headers exist
            self.logger.info("Ensuring spreadsheet headers...")
            self.sheets.ensure_headers()
            
            # Fetch unread emails
            self.logger.info("Fetching unread emails...")
            emails = self.gmail.get_unread_emails()
            stats['fetched'] = len(emails)
            
            if not emails:
                self.logger.info("No unread emails found")
                return stats
            
            self.logger.info(f"Found {len(emails)} unread email(s)")
            
            # Process each email
            for i, email in enumerate(emails, 1):
                message_id = email.get('id', 'unknown')
                self.logger.info(f"Processing email {i}/{len(emails)}: {message_id}")
                
                try:
                    # Check if already processed
                    if self.state.is_processed(message_id):
                        self.logger.info(f"Email {message_id} already processed, skipping")
                        stats['skipped'] += 1
                        continue
                    
                    # Parse email
                    email_data = self.parser.parse_email(email)
                    if not email_data:
                        self.logger.warning(f"Failed to parse email {message_id}")
                        stats['failed'] += 1
                        continue
                    
                    self.logger.info(f"Parsed: {email_data.subject} from {email_data.sender}")
                    
                    # Append to spreadsheet
                    row = email_data.to_spreadsheet_row()
                    if self.sheets.append_row(row):
                        self.logger.info(f"Successfully appended to spreadsheet")
                        
                        # Mark as processed in state
                        self.state.mark_as_processed(message_id)
                        stats['processed'] += 1
                        
                        # Mark as read in Gmail
                        if self.gmail.mark_as_read(message_id):
                            stats['marked_read'] += 1
                        else:
                            self.logger.warning(f"Failed to mark email {message_id} as read")
                    else:
                        self.logger.error(f"Failed to append email {message_id} to spreadsheet")
                        stats['failed'] += 1
                        
                except Exception as e:
                    self.logger.error(f"Error processing email {message_id}: {e}")
                    stats['failed'] += 1
                    continue
            
            # Log final statistics
            self.logger.info("=" * 60)
            self.logger.info("Processing Complete")
            self.logger.info(f"Fetched: {stats['fetched']}")
            self.logger.info(f"Processed: {stats['processed']}")
            self.logger.info(f"Skipped (duplicates): {stats['skipped']}")
            self.logger.info(f"Failed: {stats['failed']}")
            self.logger.info(f"Marked as read: {stats['marked_read']}")
            self.logger.info("=" * 60)
            
            return stats
            
        except Exception as e:
            self.logger.error(f"Fatal error in workflow: {e}")
            raise
    
    def get_status(self) -> dict:
        """
        Get current system status.
        
        Returns:
            Dictionary with system status information
        """
        try:
            return {
                'gmail_accessible': self.gmail.verify_inbox_access(),
                'sheets_accessible': self.sheets.validate_spreadsheet_access(),
                'processed_count': self.state.get_processed_count(),
                'spreadsheet_id': self.config.SPREADSHEET_ID
            }
        except Exception as e:
            self.logger.error(f"Failed to get status: {e}")
            return {}


def main():
    """Main entry point for the application."""
    
    print("\n" + "=" * 60)
    print("📧 Gmail-to-Sheets Automation System")
    print("=" * 60 + "\n")
    
    try:
        # Create orchestrator
        orchestrator = GmailToSheetsOrchestrator()
        
        # Run the workflow
        stats = orchestrator.run()
        
        # Display results
        print("\n" + "=" * 60)
        print("✅ Processing Complete!")
        print("=" * 60)
        print(f"📊 Emails fetched: {stats['fetched']}")
        print(f"✅ Emails processed: {stats['processed']}")
        print(f"⏭️  Emails skipped (duplicates): {stats['skipped']}")
        print(f"❌ Emails failed: {stats['failed']}")
        print(f"📖 Emails marked as read: {stats['marked_read']}")
        print("=" * 60)
        
        if stats['processed'] > 0:
            print(f"\n🎉 Successfully logged {stats['processed']} email(s) to Google Sheets!")
            print(f"📊 View your spreadsheet: https://docs.google.com/spreadsheets/d/{orchestrator.config.SPREADSHEET_ID}/edit")
        
        print("\n")
        return 0
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())