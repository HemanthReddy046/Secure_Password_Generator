"""
Setup script for the Secure Password Generator application.
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "A secure desktop password generator built with Python and Tkinter."

# Read requirements from requirements.txt
def read_requirements():
    requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(requirements_path):
        with open(requirements_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f.readlines() 
                   if line.strip() and not line.startswith('#')]
    return ['pyperclip>=1.8.2']

setup(
    name="secure-password-generator",
    version="1.0.0",
    author="Portfolio Project",
    author_email="developer@example.com",
    description="A secure desktop password generator with customizable options and strength analysis",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/username/secure-password-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Security",
        "Topic :: Utilities",
        "Environment :: X11 Applications :: Qt",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "pytest-cov>=3.0.0"
        ]
    },
    entry_points={
        "console_scripts": [
            "password-generator=src.app:main",
        ],
    },
    include_package_data=True,
    keywords="password generator security desktop tkinter python",
    project_urls={
        "Bug Reports": "https://github.com/username/secure-password-generator/issues",
        "Source": "https://github.com/username/secure-password-generator",
        "Documentation": "https://github.com/username/secure-password-generator#readme",
    },
)