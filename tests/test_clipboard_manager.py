"""
Unit tests for the clipboard manager module.
"""

import unittest
import time
from unittest.mock import patch, MagicMock
from src.clipboard_manager import ClipboardManager


class TestClipboardManager(unittest.TestCase):
    """Test cases for the ClipboardManager class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.clipboard_manager = ClipboardManager()
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', True)
    @patch('src.clipboard_manager.pyperclip')
    def test_copy_password_success(self, mock_pyperclip):
        """Test successful password copying."""
        mock_pyperclip.copy = MagicMock()
        
        result = self.clipboard_manager.copy_password("test_password")
        
        self.assertTrue(result)
        mock_pyperclip.copy.assert_called_once_with("test_password")
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', False)
    def test_copy_password_unavailable(self):
        """Test password copying when clipboard is unavailable."""
        result = self.clipboard_manager.copy_password("test_password")
        
        self.assertFalse(result)
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', True)
    @patch('src.clipboard_manager.pyperclip')
    def test_copy_password_with_exception(self, mock_pyperclip):
        """Test password copying with exception."""
        mock_pyperclip.copy = MagicMock(side_effect=Exception("Clipboard error"))
        
        result = self.clipboard_manager.copy_password("test_password")
        
        self.assertFalse(result)
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', True)
    @patch('src.clipboard_manager.pyperclip')
    def test_clear_clipboard_success(self, mock_pyperclip):
        """Test successful clipboard clearing."""
        mock_pyperclip.copy = MagicMock()
        
        result = self.clipboard_manager.clear_clipboard()
        
        self.assertTrue(result)
        mock_pyperclip.copy.assert_called_once_with("")
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', False)
    def test_clear_clipboard_unavailable(self):
        """Test clipboard clearing when unavailable."""
        result = self.clipboard_manager.clear_clipboard()
        
        self.assertFalse(result)
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', True)
    @patch('src.clipboard_manager.pyperclip')
    def test_get_clipboard_content_success(self, mock_pyperclip):
        """Test successful clipboard content retrieval."""
        mock_pyperclip.paste = MagicMock(return_value="clipboard_content")
        
        result = self.clipboard_manager.get_clipboard_content()
        
        self.assertEqual(result, "clipboard_content")
        mock_pyperclip.paste.assert_called_once()
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', False)
    def test_get_clipboard_content_unavailable(self):
        """Test clipboard content retrieval when unavailable."""
        result = self.clipboard_manager.get_clipboard_content()
        
        self.assertEqual(result, "")
    
    @patch('src.clipboard_manager.CLIPBOARD_AVAILABLE', True)
    @patch('src.clipboard_manager.pyperclip')
    def test_get_clipboard_content_with_exception(self, mock_pyperclip):
        """Test clipboard content retrieval with exception."""
        mock_pyperclip.paste = MagicMock(side_effect=Exception("Paste error"))
        
        result = self.clipboard_manager.get_clipboard_content()
        
        self.assertEqual(result, "")
    
    def test_is_available(self):
        """Test clipboard availability check."""
        # This will depend on whether pyperclip is actually installed
        result = self.clipboard_manager.is_available()
        self.assertIsInstance(result, bool)
    
    def test_cancel_auto_clear(self):
        """Test canceling auto-clear timer."""
        # This is mainly to ensure the method exists and doesn't crash
        self.clipboard_manager.cancel_auto_clear()
        
        # Should be able to call multiple times without issues
        self.clipboard_manager.cancel_auto_clear()


if __name__ == '__main__':
    unittest.main()