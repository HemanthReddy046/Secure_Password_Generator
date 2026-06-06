"""
Clipboard Management Module
Handles copying passwords to clipboard with optional auto-clear functionality.
"""

import threading
import time
from typing import Optional


try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False


class ClipboardManager:
    """
    Manages clipboard operations for password copying.
    
    Provides secure clipboard operations with optional auto-clear functionality
    to enhance security by automatically clearing sensitive data.
    """
    
    def __init__(self):
        """Initialize the clipboard manager."""
        self._clear_timer: Optional[threading.Timer] = None
    
    def is_available(self) -> bool:
        """
        Check if clipboard functionality is available.
        
        Returns:
            bool: True if pyperclip is available, False otherwise
        """
        return CLIPBOARD_AVAILABLE
    
    def copy_password(self, password: str, auto_clear_seconds: Optional[int] = None) -> bool:
        """
        Copy password to clipboard with optional auto-clear.
        
        Args:
            password (str): Password to copy to clipboard
            auto_clear_seconds (Optional[int]): Seconds after which to clear clipboard
            
        Returns:
            bool: True if copy was successful, False otherwise
        """
        if not self.is_available():
            return False
        
        try:
            # Cancel any existing clear timer
            if self._clear_timer:
                self._clear_timer.cancel()
            
            # Copy password to clipboard
            pyperclip.copy(password)
            
            # Set up auto-clear if requested
            if auto_clear_seconds and auto_clear_seconds > 0:
                self._clear_timer = threading.Timer(
                    auto_clear_seconds, 
                    self._clear_clipboard
                )
                self._clear_timer.start()
            
            return True
        
        except Exception as e:
            print(f"Failed to copy to clipboard: {e}")
            return False
    
    def clear_clipboard(self) -> bool:
        """
        Manually clear the clipboard.
        
        Returns:
            bool: True if clear was successful, False otherwise
        """
        if not self.is_available():
            return False
        
        try:
            pyperclip.copy("")
            return True
        except Exception as e:
            print(f"Failed to clear clipboard: {e}")
            return False
    
    def _clear_clipboard(self):
        """Internal method to clear clipboard (used by timer)."""
        self.clear_clipboard()
    
    def get_clipboard_content(self) -> str:
        """
        Get current clipboard content.
        
        Returns:
            str: Current clipboard content or empty string if unavailable
        """
        if not self.is_available():
            return ""
        
        try:
            return pyperclip.paste()
        except Exception:
            return ""
    
    def cancel_auto_clear(self):
        """Cancel any pending auto-clear operation."""
        if self._clear_timer:
            self._clear_timer.cancel()
            self._clear_timer = None