#!/usr/bin/env python3
"""
Secure Password Generator Application
A modern desktop application for generating cryptographically secure passwords.

Author: Portfolio Project
License: MIT
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui import PasswordGeneratorUI


def main():
    """Main entry point for the application."""
    try:
        app = PasswordGeneratorUI()
        app.run()
    except KeyboardInterrupt:
        print("\nApplication terminated by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()