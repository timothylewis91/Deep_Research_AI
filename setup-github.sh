#!/bin/bash

# GitHub Repository Setup Script
# Run this after creating files to initialize Git and push to GitHub

echo "🚀 Deep Research - GitHub Setup"
echo "================================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "✗ Git is not installed. Please install Git from https://git-scm.com/"
    exit 1
fi
echo "✓ Git found: $(git --version)"

# Check if .env exists and warn user
if [ -f ".env" ]; then
    echo ""
    echo "⚠️  WARNING: .env file detected!"
    echo "   This file contains your API keys and should NOT be pushed to GitHub."
    echo "   The .gitignore file will prevent this, but please verify!"
    echo ""
fi

# Get GitHub repository information
echo "GitHub Repository Setup"
echo "----------------------"
echo ""

read -p "Enter your GitHub username: " username
read -p "Enter repository name (default: deep-research): " repoName
repoName=${repoName:-deep-research}

echo ""
echo "Repository will be: https://github.com/$username/$repoName"
echo ""

read -p "Continue? (y/n): " confirm
if [ "$confirm" != "y" ]; then
    echo "Setup cancelled."
    exit 0
fi

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    echo ""
    echo "Initializing Git repository..."
    git init
    echo "✓ Git initialized"
else
    echo ""
    echo "✓ Git already initialized"
fi

# Add all files
echo ""
echo "Adding files to Git..."
git add .

# Show what will be committed
echo ""
echo "Files to be committed:"
git status --short

# Verify .env is NOT in the list
if git status --short | grep -q "^\s*[AM].*\.env$" && ! git status --short | grep -q ".env.example"; then
    echo ""
    echo "❌ ERROR: .env file is about to be committed!"
    echo "   This would expose your API keys!"
    echo "   Please check your .gitignore file."
    exit 1
fi

echo ""
echo "✓ .env file is properly ignored"

# Commit
echo ""
read -p "Enter commit message (default: 'Initial commit: Deep Research app'): " commitMessage
commitMessage=${commitMessage:-"Initial commit: Deep Research app"}

git commit -m "$commitMessage"
echo "✓ Changes committed"

# Set main branch
echo ""
echo "Setting main branch..."
git branch -M main
echo "✓ Branch set to main"

# Add remote
echo ""
echo "Adding GitHub remote..."
remoteUrl="https://github.com/$username/$repoName.git"
git remote remove origin 2>/dev/null
git remote add origin "$remoteUrl"
echo "✓ Remote added: $remoteUrl"

# Instructions for creating repository
echo ""
echo "================================"
echo "NEXT STEPS:"
echo "================================"
echo ""
echo "1. Go to GitHub and create a new repository:"
echo "   https://github.com/new"
echo ""
echo "2. Repository settings:"
echo "   - Name: $repoName"
echo "   - Description: AI-powered research assistant that automates web research"
echo "   - Visibility: Public or Private (your choice)"
echo "   - DO NOT initialize with README, .gitignore, or license"
echo ""
echo "3. After creating the repository, press Enter here to push..."
read

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 SUCCESS! Your code is now on GitHub!"
    echo ""
    echo "Repository: https://github.com/$username/$repoName"
    echo ""
    echo "Next steps:"
    echo "1. Visit your repository on GitHub"
    echo "2. Add repository description and topics"
    echo "3. Enable GitHub Actions (if prompted)"
    echo "4. Follow DEPLOYMENT.md to deploy to Vercel/Railway"
    echo ""
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "1. Repository doesn't exist on GitHub yet"
    echo "2. Authentication failed (may need to set up SSH key or token)"
    echo "3. Network connection issues"
    echo ""
    echo "To push manually later, run: git push -u origin main"
fi

echo ""
read -p "Press Enter to exit..."
