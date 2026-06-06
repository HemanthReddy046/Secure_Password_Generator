"""
Secure Password Generator Module
Generates cryptographically secure passwords using Python's secrets module.
"""

import secrets
import string
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class PasswordConfig:
    """Configuration for password generation."""
    length: int = 12
    uppercase: bool = True
    lowercase: bool = True
    numbers: bool = True
    symbols: bool = True
    exclude_ambiguous: bool = False


class PasswordGenerator:
    """
    A secure password generator using Python's secrets module.
    
    This class provides methods to generate cryptographically secure passwords
    with customizable character sets and strength analysis.
    """
    
    # Character sets
    UPPERCASE_LETTERS = string.ascii_uppercase
    LOWERCASE_LETTERS = string.ascii_lowercase
    DIGITS = string.digits
    SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Ambiguous characters to exclude if requested
    AMBIGUOUS_CHARS = "0O1lI"
    
    def __init__(self):
        """Initialize the password generator."""
        pass
    
    def generate_password(self, config: PasswordConfig) -> str:
        """
        Generate a secure password based on the provided configuration.
        
        Args:
            config (PasswordConfig): Password generation configuration
            
        Returns:
            str: Generated password
            
        Raises:
            ValueError: If no character types are selected or length is invalid
        """
        if config.length < 1:
            raise ValueError("Password length must be at least 1")
        
        # Build character set based on configuration
        charset = self._build_charset(config)
        
        if not charset:
            raise ValueError("At least one character type must be selected")
        
        # Generate password ensuring at least one character from each selected type
        password = self._generate_with_requirements(charset, config)
        
        return password
    
    def _build_charset(self, config: PasswordConfig) -> str:
        """
        Build the character set based on configuration.
        
        Args:
            config (PasswordConfig): Password configuration
            
        Returns:
            str: Available characters for password generation
        """
        charset = ""
        
        if config.uppercase:
            charset += self.UPPERCASE_LETTERS
        if config.lowercase:
            charset += self.LOWERCASE_LETTERS
        if config.numbers:
            charset += self.DIGITS
        if config.symbols:
            charset += self.SYMBOLS
        
        # Remove ambiguous characters if requested
        if config.exclude_ambiguous:
            charset = ''.join(c for c in charset if c not in self.AMBIGUOUS_CHARS)
        
        return charset
    
    def _generate_with_requirements(self, charset: str, config: PasswordConfig) -> str:
        """
        Generate password ensuring at least one character from each selected type.
        
        Args:
            charset (str): Available characters
            config (PasswordConfig): Password configuration
            
        Returns:
            str: Generated password meeting requirements
        """
        required_chars = []
        
        # Ensure at least one character from each selected type
        if config.uppercase:
            chars = self.UPPERCASE_LETTERS
            if config.exclude_ambiguous:
                chars = ''.join(c for c in chars if c not in self.AMBIGUOUS_CHARS)
            required_chars.append(secrets.choice(chars))
        
        if config.lowercase:
            chars = self.LOWERCASE_LETTERS
            if config.exclude_ambiguous:
                chars = ''.join(c for c in chars if c not in self.AMBIGUOUS_CHARS)
            required_chars.append(secrets.choice(chars))
        
        if config.numbers:
            chars = self.DIGITS
            if config.exclude_ambiguous:
                chars = ''.join(c for c in chars if c not in self.AMBIGUOUS_CHARS)
            required_chars.append(secrets.choice(chars))
        
        if config.symbols:
            required_chars.append(secrets.choice(self.SYMBOLS))
        
        # Generate remaining characters
        remaining_length = config.length - len(required_chars)
        if remaining_length > 0:
            random_chars = [secrets.choice(charset) for _ in range(remaining_length)]
            required_chars.extend(random_chars)
        elif remaining_length < 0:
            # If password is shorter than required chars, just use random selection
            required_chars = [secrets.choice(charset) for _ in range(config.length)]
        
        # Shuffle the password to avoid predictable patterns
        password_list = required_chars.copy()
        for i in range(len(password_list) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            password_list[i], password_list[j] = password_list[j], password_list[i]
        
        return ''.join(password_list)
    
    def analyze_strength(self, password: str) -> Dict[str, any]:
        """
        Analyze password strength and provide detailed feedback.
        
        Args:
            password (str): Password to analyze
            
        Returns:
            Dict: Password strength analysis including score, level, and feedback
        """
        if not password:
            return {
                'score': 0,
                'level': 'Very Weak',
                'feedback': ['Password cannot be empty'],
                'entropy': 0
            }
        
        score = 0
        feedback = []
        
        # Length scoring
        length = len(password)
        if length >= 12:
            score += 25
        elif length >= 8:
            score += 15
        elif length >= 6:
            score += 10
        else:
            feedback.append("Password should be at least 8 characters long")
        
        # Character variety scoring
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.SYMBOLS for c in password)
        
        char_types = sum([has_lower, has_upper, has_digit, has_symbol])
        score += char_types * 15
        
        if char_types < 3:
            feedback.append("Use a mix of uppercase, lowercase, numbers, and symbols")
        
        # Pattern detection
        if self._has_common_patterns(password):
            score -= 10
            feedback.append("Avoid common patterns like '123' or 'abc'")
        
        # Repetition penalty
        if self._has_repetition(password):
            score -= 5
            feedback.append("Avoid repeating characters")
        
        # Calculate entropy
        charset_size = 0
        if has_lower:
            charset_size += 26
        if has_upper:
            charset_size += 26
        if has_digit:
            charset_size += 10
        if has_symbol:
            charset_size += len(self.SYMBOLS)
        
        entropy = length * (charset_size.bit_length() - 1) if charset_size > 0 else 0
        
        # Determine strength level
        if score >= 80:
            level = "Very Strong"
        elif score >= 60:
            level = "Strong"
        elif score >= 40:
            level = "Medium"
        elif score >= 20:
            level = "Weak"
        else:
            level = "Very Weak"
        
        if not feedback:
            feedback.append("Great password!")
        
        return {
            'score': max(0, min(100, score)),
            'level': level,
            'feedback': feedback,
            'entropy': entropy
        }
    
    def _has_common_patterns(self, password: str) -> bool:
        """Check for common patterns in password."""
        common_patterns = [
            '123', '234', '345', '456', '567', '678', '789',
            'abc', 'bcd', 'cde', 'def', 'efg', 'fgh',
            'qwe', 'wer', 'ert', 'rty', 'tyu', 'yui',
            'asd', 'sdf', 'dfg', 'fgh', 'ghj', 'hjk'
        ]
        
        password_lower = password.lower()
        for pattern in common_patterns:
            if pattern in password_lower or pattern[::-1] in password_lower:
                return True
        
        return False
    
    def _has_repetition(self, password: str) -> bool:
        """Check for character repetition."""
        for i in range(len(password) - 2):
            if password[i] == password[i + 1] == password[i + 2]:
                return True
        return False