#!/usr/bin/env python3
"""
Secure Password Generator Web Application
A Flask web application for generating cryptographically secure passwords.

Deployable on platforms like Render, Heroku, Vercel, etc.

Author: Portfolio Project
License: MIT
"""

import os
from flask import Flask, render_template, request, jsonify
from src.password_generator import PasswordGenerator, PasswordConfig

app = Flask(__name__)
generator = PasswordGenerator()

@app.route('/')
def index():
    """Serve the main application page."""
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_password():
    """Generate a password based on provided configuration."""
    try:
        data = request.get_json()
        
        # Create configuration from request data
        config = PasswordConfig(
            length=int(data.get('length', 12)),
            uppercase=data.get('uppercase', True),
            lowercase=data.get('lowercase', True),
            numbers=data.get('numbers', True),
            symbols=data.get('symbols', True),
            exclude_ambiguous=data.get('exclude_ambiguous', False)
        )
        
        # Generate password
        password = generator.generate_password(config)
        
        # Analyze strength
        analysis = generator.analyze_strength(password)
        
        return jsonify({
            'success': True,
            'password': password,
            'analysis': analysis
        })
        
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'An unexpected error occurred'
        }), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_password():
    """Analyze the strength of a provided password."""
    try:
        data = request.get_json()
        password = data.get('password', '')
        
        analysis = generator.analyze_strength(password)
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'An unexpected error occurred'
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint for deployment platforms."""
    return jsonify({
        'status': 'healthy',
        'service': 'Secure Password Generator'
    })

if __name__ == '__main__':
    # Get port from environment variable (required for platforms like Render)
    port = int(os.environ.get('PORT', 5000))
    # Run in production mode for deployment
    app.run(host='0.0.0.0', port=port, debug=False)