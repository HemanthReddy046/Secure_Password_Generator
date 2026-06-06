"""
Unit tests for the password generator module.
"""

import unittest
import string
from src.password_generator import PasswordGenerator, PasswordConfig


class TestPasswordGenerator(unittest.TestCase):
    """Test cases for the PasswordGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.generator = PasswordGenerator()
    
    def test_generate_password_default_config(self):
        """Test password generation with default configuration."""
        config = PasswordConfig()
        password = self.generator.generate_password(config)
        
        self.assertEqual(len(password), 12)
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(any(c in PasswordGenerator.SYMBOLS for c in password))
    
    def test_generate_password_custom_length(self):
        """Test password generation with custom length."""
        for length in [4, 8, 16, 32, 64]:
            config = PasswordConfig(length=length)
            password = self.generator.generate_password(config)
            self.assertEqual(len(password), length)
    
    def test_generate_password_uppercase_only(self):
        """Test password generation with uppercase letters only."""
        config = PasswordConfig(
            length=10,
            uppercase=True,
            lowercase=False,
            numbers=False,
            symbols=False
        )
        password = self.generator.generate_password(config)
        
        self.assertEqual(len(password), 10)
        self.assertTrue(all(c.isupper() for c in password))
    
    def test_generate_password_lowercase_only(self):
        """Test password generation with lowercase letters only."""
        config = PasswordConfig(
            length=10,
            uppercase=False,
            lowercase=True,
            numbers=False,
            symbols=False
        )
        password = self.generator.generate_password(config)
        
        self.assertEqual(len(password), 10)
        self.assertTrue(all(c.islower() for c in password))
    
    def test_generate_password_numbers_only(self):
        """Test password generation with numbers only."""
        config = PasswordConfig(
            length=10,
            uppercase=False,
            lowercase=False,
            numbers=True,
            symbols=False
        )
        password = self.generator.generate_password(config)
        
        self.assertEqual(len(password), 10)
        self.assertTrue(all(c.isdigit() for c in password))
    
    def test_generate_password_symbols_only(self):
        """Test password generation with symbols only."""
        config = PasswordConfig(
            length=10,
            uppercase=False,
            lowercase=False,
            numbers=False,
            symbols=True
        )
        password = self.generator.generate_password(config)
        
        self.assertEqual(len(password), 10)
        self.assertTrue(all(c in PasswordGenerator.SYMBOLS for c in password))
    
    def test_generate_password_exclude_ambiguous(self):
        """Test password generation excluding ambiguous characters."""
        config = PasswordConfig(
            length=50,  # Larger password to increase chance of ambiguous chars
            exclude_ambiguous=True
        )
        password = self.generator.generate_password(config)
        
        ambiguous_chars = PasswordGenerator.AMBIGUOUS_CHARS
        self.assertFalse(any(c in ambiguous_chars for c in password))
    
    def test_generate_password_invalid_length(self):
        """Test password generation with invalid length."""
        config = PasswordConfig(length=0)
        
        with self.assertRaises(ValueError):
            self.generator.generate_password(config)
    
    def test_generate_password_no_character_types(self):
        """Test password generation with no character types selected."""
        config = PasswordConfig(
            uppercase=False,
            lowercase=False,
            numbers=False,
            symbols=False
        )
        
        with self.assertRaises(ValueError):
            self.generator.generate_password(config)
    
    def test_password_uniqueness(self):
        """Test that generated passwords are unique."""
        config = PasswordConfig(length=16)
        passwords = set()
        
        # Generate 100 passwords and check they're all unique
        for _ in range(100):
            password = self.generator.generate_password(config)
            passwords.add(password)
        
        # Should have 100 unique passwords
        self.assertEqual(len(passwords), 100)
    
    def test_analyze_strength_empty_password(self):
        """Test strength analysis of empty password."""
        analysis = self.generator.analyze_strength("")
        
        self.assertEqual(analysis['score'], 0)
        self.assertEqual(analysis['level'], 'Very Weak')
        self.assertIn('Password cannot be empty', analysis['feedback'])
    
    def test_analyze_strength_weak_password(self):
        """Test strength analysis of weak password."""
        analysis = self.generator.analyze_strength("123")
        
        self.assertLess(analysis['score'], 40)
        self.assertIn(analysis['level'], ['Very Weak', 'Weak'])
    
    def test_analyze_strength_strong_password(self):
        """Test strength analysis of strong password."""
        analysis = self.generator.analyze_strength("Tr0ub4dor&3")
        
        self.assertGreater(analysis['score'], 60)
        self.assertIn(analysis['level'], ['Strong', 'Very Strong'])
    
    def test_analyze_strength_common_patterns(self):
        """Test detection of common patterns."""
        passwords_with_patterns = ["password123", "abc123def", "qwerty789"]
        
        for password in passwords_with_patterns:
            analysis = self.generator.analyze_strength(password)
            # Should detect patterns and reduce score
            self.assertIn('common patterns', ' '.join(analysis['feedback']).lower())
    
    def test_analyze_strength_repetition(self):
        """Test detection of character repetition."""
        password_with_repetition = "aaabbbccc123"
        analysis = self.generator.analyze_strength(password_with_repetition)
        
        # Should detect repetition
        self.assertIn('repeating', ' '.join(analysis['feedback']).lower())


class TestPasswordConfig(unittest.TestCase):
    """Test cases for the PasswordConfig class."""
    
    def test_default_config(self):
        """Test default password configuration."""
        config = PasswordConfig()
        
        self.assertEqual(config.length, 12)
        self.assertTrue(config.uppercase)
        self.assertTrue(config.lowercase)
        self.assertTrue(config.numbers)
        self.assertTrue(config.symbols)
        self.assertFalse(config.exclude_ambiguous)
    
    def test_custom_config(self):
        """Test custom password configuration."""
        config = PasswordConfig(
            length=20,
            uppercase=False,
            lowercase=True,
            numbers=True,
            symbols=False,
            exclude_ambiguous=True
        )
        
        self.assertEqual(config.length, 20)
        self.assertFalse(config.uppercase)
        self.assertTrue(config.lowercase)
        self.assertTrue(config.numbers)
        self.assertFalse(config.symbols)
        self.assertTrue(config.exclude_ambiguous)


if __name__ == '__main__':
    unittest.main()