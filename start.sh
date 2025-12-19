#!/bin/bash

# Quick Start Script for Deep Research
echo "🔎 Deep Research - Quick Start Setup"
echo "====================================="
echo ""

# Check Python installation
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
    echo "✓ Python found: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
    echo "✓ Python found: $(python --version)"
else
    echo "✗ Python not found. Please install Python 3.9+ from https://www.python.org/downloads/"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo ""
    echo "Creating .env file from .env.example..."
    
    if [ -f ".env.example" ]; then
        cp ".env.example" ".env"
        echo "✓ .env file created!"
        echo ""
        echo "🔑 IMPORTANT: Please edit .env and add your API keys:"
        echo "   1. OpenAI API Key (from https://platform.openai.com/api-keys)"
        echo "   2. Resend API Key (from https://resend.com/api-keys)"
        echo ""
        echo "Press Enter after you've added your API keys to .env..."
        read
    else
        echo "✗ .env.example not found. Please create .env manually."
        exit 1
    fi
fi

# Install dependencies
echo ""
echo "Installing Python dependencies..."
$PYTHON_CMD -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully!"
else
    echo "✗ Failed to install dependencies. Please check the error above."
    exit 1
fi

# Reminder about email configuration
echo ""
echo "📧 REMINDER: Update your email in email_agent.py (line 44)"
echo "   Change: \"to\": [\"your.email@example.com\"]"
echo ""

# Launch the app
echo "🚀 Launching Deep Research..."
echo ""
$PYTHON_CMD deep_research.py
