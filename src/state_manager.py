"""
State Manager module for Gmail-to-Sheets automation system.

This module tracks processed emails to prevent duplicate processing
using a persistent JSON file for state storage.
"""

import json
import logging
import os
from typing import Set, Optional
from threading import Lock

# Import configuration
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config


class StateManager:
    """
    Manages processed email IDs to prevent duplicate processing.
    
    This class provides:
    - Loading processed IDs from file
    - Checking if an email has been processed
    - Marking emails as processed
    - Atomic file operations for state persistence
    """
    
    def __init__(self, state_file: Optional[str] = None):
        """
        Initialize the state manager.
        
        Args:
            state_file: Path to state file (defaults to config value)
        """
        self.config = Config
        self.state_file = state_file or self.config.PROCESSED_IDS_FILE
        self.processed_ids: Set[str] = set()
        self.lock = Lock()  # Thread-safe operations
        self.logger = logging.getLogger(__name__)
        
        # Set up logging
        logging.basicConfig(
            level=getattr(logging, self.config.LOG_LEVEL),
            format=self.config.LOG_FORMAT
        )
        
        # Load existing state
        self.load_processed_ids()
    
    def load_processed_ids(self) -> Set[str]:
        """
        Load previously processed email IDs from file.
        
        Returns:
            Set of processed email IDs
        """
        try:
            if os.path.exists(self.state_file):
                self.logger.info(f"Loading processed IDs from {self.state_file}")
                
                with open(self.state_file, 'r') as f:
                    data = json.load(f)
                    self.processed_ids = set(data.get('processed_ids', []))
                
                self.logger.info(f"Loaded {len(self.processed_ids)} processed email IDs")
            else:
                self.logger.info("No existing state file found, starting fresh")
                self.processed_ids = set()
            
            return self.processed_ids
            
        except json.JSONDecodeError as e:
            self.logger.error(f"Corrupted state file, starting fresh: {e}")
            self.processed_ids = set()
            return self.processed_ids
        except Exception as e:
            self.logger.error(f"Failed to load processed IDs: {e}")
            self.processed_ids = set()
            return self.processed_ids
    
    def is_processed(self, message_id: str) -> bool:
        """
        Check if an email has been processed.
        
        Args:
            message_id: Gmail message ID
            
        Returns:
            True if already processed, False otherwise
        """
        with self.lock:
            return message_id in self.processed_ids
    
    def mark_as_processed(self, message_id: str) -> bool:
        """
        Mark an email as processed and persist to file.
        
        Args:
            message_id: Gmail message ID
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with self.lock:
                # Add to in-memory set
                self.processed_ids.add(message_id)
                
                # Persist to file immediately
                self.save_state()
                
                self.logger.debug(f"Marked email {message_id} as processed")
                return True
                
        except Exception as e:
            self.logger.error(f"Failed to mark email {message_id} as processed: {e}")
            return False
    
    def save_state(self) -> bool:
        """
        Save the current state to file.
        
        This method implements atomic write operations to prevent corruption.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            # Prepare data
            data = {
                'processed_ids': list(self.processed_ids),
                'count': len(self.processed_ids)
            }
            
            # Write to temporary file first (atomic operation)
            temp_file = f"{self.state_file}.tmp"
            with open(temp_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            # Rename to actual file (atomic on most systems)
            if os.path.exists(self.state_file):
                os.remove(self.state_file)
            os.rename(temp_file, self.state_file)
            
            self.logger.debug(f"State saved: {len(self.processed_ids)} processed IDs")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save state: {e}")
            # Clean up temp file if it exists
            if os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except:
                    pass
            return False
    
    def get_processed_count(self) -> int:
        """
        Get the number of processed emails.
        
        Returns:
            Count of processed emails
        """
        with self.lock:
            return len(self.processed_ids)
    
    def clear_state(self) -> bool:
        """
        Clear all processed IDs (use with caution!).
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with self.lock:
                self.processed_ids.clear()
                self.save_state()
            
            self.logger.warning("State cleared - all emails will be reprocessed")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to clear state: {e}")
            return False
    
    def remove_processed_id(self, message_id: str) -> bool:
        """
        Remove a specific email ID from processed list.
        
        Args:
            message_id: Gmail message ID to remove
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with self.lock:
                if message_id in self.processed_ids:
                    self.processed_ids.remove(message_id)
                    self.save_state()
                    self.logger.info(f"Removed {message_id} from processed list")
                    return True
                else:
                    self.logger.warning(f"Email {message_id} not in processed list")
                    return False
                    
        except Exception as e:
            self.logger.error(f"Failed to remove processed ID: {e}")
            return False
    
    def get_state_info(self) -> dict:
        """
        Get information about the current state.
        
        Returns:
            Dictionary with state information
        """
        with self.lock:
            return {
                'processed_count': len(self.processed_ids),
                'state_file': self.state_file,
                'file_exists': os.path.exists(self.state_file)
            }


# Convenience function for external modules
def get_state_manager(state_file: Optional[str] = None) -> StateManager:
    """
    Get a configured state manager instance.
    
    Args:
        state_file: Path to state file (optional)
        
    Returns:
        StateManager: Configured state manager
    """
    return StateManager(state_file)