# 🔐 Secure Password Generator

A modern, professional desktop password generator built with Python and Tkinter. This application creates cryptographically secure passwords with customizable complexity options, real-time strength analysis, and seamless clipboard integration.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Tests](https://img.shields.io/badge/Tests-27%20passing-brightgreen.svg)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen.svg)

## ✨ Features

### 🛡️ Security First
- **Cryptographically Secure**: Uses Python's `secrets` module instead of `random` for true security
- **No Predictable Patterns**: Advanced algorithms ensure truly random password generation
- **Auto-Clear Clipboard**: Automatically clears sensitive data from clipboard after 30 seconds

### 🎨 Modern Interface
- **Intuitive GUI**: Clean, professional Tkinter interface with modern styling
- **Real-Time Feedback**: Live password strength analysis as you adjust settings
- **Responsive Design**: Scales beautifully across different screen sizes
- **Keyboard Shortcuts**: F5 to generate, Ctrl+C to copy, Escape to clear

### 🔧 Customizable Options
- **Flexible Length**: Generate passwords from 4 to 128 characters
- **Character Types**: Toggle uppercase, lowercase, numbers, and symbols
- **Exclude Ambiguous**: Option to exclude confusing characters (0, O, 1, l, I)
- **Smart Requirements**: Ensures at least one character from each selected type

### 📊 Password Analysis
- **Strength Meter**: Visual representation of password strength (0-100)
- **Detailed Feedback**: Specific suggestions for improvement
- **Entropy Calculation**: Technical strength measurement in bits
- **Pattern Detection**: Identifies and warns about common patterns

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Quick Start
1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Secure-Password-Generator-App.git
   cd Secure-Password-Generator-App
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python src/app.py
   ```

### Alternative Installation
```bash
# Install as a package
pip install -e .

# Run from anywhere
password-generator
```

### 🎯 Usage

### Basic Operation
1. **Launch** the application
2. **Adjust** password length using the slider (4-128 characters)
3. **Select** desired character types with checkboxes
4. **Generate** password by clicking the button or pressing F5
5. **Copy** to clipboard with the prominent blue "📋 Copy to Clipboard" button
6. **Paste** your secure password anywhere you need it!

### Clipboard Features
- **🔵 Prominent Copy Button**: Large, blue "📋 Copy to Clipboard" button
- **⌨️ Keyboard Shortcut**: Press `Ctrl+C` to copy instantly
- **🔒 Auto-Clear Security**: Clipboard automatically clears after 30 seconds
- **✅ Success Notification**: Shows "Password copied!" confirmation
- **🛡️ Error Handling**: Warns if clipboard is unavailable

### Advanced Features
- **Strength Analysis**: Monitor the strength meter and follow feedback suggestions
- **Keyboard Shortcuts**:
  - `F5` - Generate new password
  - `Ctrl+C` - Copy to clipboard
  - `Escape` - Clear current password
- **Auto-Clear**: Clipboard automatically clears after 30 seconds for security

### Character Types
- ✅ **Uppercase Letters** (A-Z): Traditional capital letters
- ✅ **Lowercase Letters** (a-z): Standard lowercase letters  
- ✅ **Numbers** (0-9): Numeric digits
- ✅ **Symbols** (!@#$%^&*): Special characters for complexity
- ⚠️ **Exclude Ambiguous**: Removes confusing characters (0,O,1,l,I)

## 🏗️ Project Structure

```
secure-password-generator/
│
├── src/                          # Source code
│   ├── app.py                   # Main application entry point
│   ├── password_generator.py    # Core password generation logic
│   ├── clipboard_manager.py     # Clipboard operations
│   └── ui.py                    # User interface components
│
├── tests/                       # Unit tests
│   ├── test_password_generator.py
│   └── test_clipboard_manager.py
│
├── screenshots/                 # Application screenshots
├── requirements.txt             # Python dependencies
├── setup.py                    # Package configuration
├── README.md                   # This file
├── LICENSE                     # MIT License
└── .gitignore                  # Git ignore rules
```

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html

# Run specific test file
python -m pytest tests/test_password_generator.py -v
```

## 🛠️ Technologies Used

- **Python 3.7+**: Core programming language
- **Tkinter**: GUI framework (built into Python)
- **secrets**: Cryptographically secure random number generation
- **pyperclip**: Cross-platform clipboard operations
- **unittest**: Testing framework
- **threading**: Auto-clear clipboard functionality

## 🔮 Future Enhancements

- [ ] **Dark Mode**: Toggle between light and dark themes
- [ ] **Password History**: Secure local storage of generated passwords
- [ ] **Export Options**: Save passwords to encrypted files
- [ ] **Pronunciation Guide**: Phonetic breakdown for complex passwords
- [ ] **Batch Generation**: Create multiple passwords at once
- [ ] **Custom Rules**: User-defined character sets and patterns
- [ ] **Integration**: Browser extension and API endpoints

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/Secure-Password-Generator-App.git

# Install development dependencies
pip install -e ".[dev]"

# Run tests
python -m pytest

# Format code
black src/ tests/

# Lint code
flake8 src/ tests/
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Python Software Foundation for the excellent `secrets` module
- The Tkinter community for GUI development resources
- Security researchers who emphasize the importance of cryptographically secure password generation

## 📧 Contact

**Project Developer**: Portfolio Project  
**GitHub**: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)  
**LinkedIn**: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)

---

⭐ **Star this repository if it helped you create secure passwords!**# Secure_Password_Generator
