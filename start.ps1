# Quick Start Script for Deep Research

Write-Host "🔎 Deep Research - Quick Start Setup" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found. Please install Python 3.9+ from https://www.python.org/downloads/" -ForegroundColor Red
    exit 1
}

# Check if .env exists
if (-Not (Test-Path ".env")) {
    Write-Host ""
    Write-Host "⚠️  .env file not found!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Creating .env file from .env.example..." -ForegroundColor Yellow
    
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Host "✓ .env file created!" -ForegroundColor Green
        Write-Host ""
        Write-Host "🔑 IMPORTANT: Please edit .env and add your API keys:" -ForegroundColor Red
        Write-Host "   1. OpenAI API Key (from https://platform.openai.com/api-keys)" -ForegroundColor White
        Write-Host "   2. Resend API Key (from https://resend.com/api-keys)" -ForegroundColor White
        Write-Host ""
        Write-Host "Press Enter after you've added your API keys to .env..." -ForegroundColor Yellow
        Read-Host
    } else {
        Write-Host "✗ .env.example not found. Please create .env manually." -ForegroundColor Red
        exit 1
    }
}

# Install dependencies
Write-Host ""
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies. Please check the error above." -ForegroundColor Red
    exit 1
}

# Reminder about email configuration
Write-Host ""
Write-Host "📧 REMINDER: Update your email in email_agent.py (line 44)" -ForegroundColor Yellow
Write-Host "   Change: `"to`": [`"your.email@example.com`"]" -ForegroundColor White
Write-Host ""

# Launch the app
Write-Host "🚀 Launching Deep Research..." -ForegroundColor Cyan
Write-Host ""
python deep_research.py
