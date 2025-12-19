# GitHub Repository Setup Script
# Run this after creating files to initialize Git and push to GitHub

Write-Host "🚀 Deep Research - GitHub Setup" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
$gitVersion = git --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Git is not installed. Please install Git from https://git-scm.com/" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Git found: $gitVersion" -ForegroundColor Green

# Check if .env exists and warn user
if (Test-Path ".env") {
    Write-Host ""
    Write-Host "⚠️  WARNING: .env file detected!" -ForegroundColor Yellow
    Write-Host "   This file contains your API keys and should NOT be pushed to GitHub." -ForegroundColor Yellow
    Write-Host "   The .gitignore file will prevent this, but please verify!" -ForegroundColor Yellow
    Write-Host ""
}

# Get GitHub repository information
Write-Host "GitHub Repository Setup" -ForegroundColor Cyan
Write-Host "----------------------" -ForegroundColor Cyan
Write-Host ""

$username = Read-Host "Enter your GitHub username"
$repoName = Read-Host "Enter repository name (default: deep-research)"
if ([string]::IsNullOrWhiteSpace($repoName)) {
    $repoName = "deep-research"
}

Write-Host ""
Write-Host "Repository will be: https://github.com/$username/$repoName" -ForegroundColor Green
Write-Host ""

$confirm = Read-Host "Continue? (y/n)"
if ($confirm -ne "y") {
    Write-Host "Setup cancelled." -ForegroundColor Yellow
    exit 0
}

# Initialize git if not already initialized
if (-Not (Test-Path ".git")) {
    Write-Host ""
    Write-Host "Initializing Git repository..." -ForegroundColor Yellow
    git init
    Write-Host "✓ Git initialized" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "✓ Git already initialized" -ForegroundColor Green
}

# Add all files
Write-Host ""
Write-Host "Adding files to Git..." -ForegroundColor Yellow
git add .

# Show what will be committed
Write-Host ""
Write-Host "Files to be committed:" -ForegroundColor Cyan
git status --short

# Verify .env is NOT in the list
$envInGit = git status --short | Select-String ".env"
if ($envInGit -and -not ($envInGit -match ".env.example")) {
    Write-Host ""
    Write-Host "❌ ERROR: .env file is about to be committed!" -ForegroundColor Red
    Write-Host "   This would expose your API keys!" -ForegroundColor Red
    Write-Host "   Please check your .gitignore file." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "✓ .env file is properly ignored" -ForegroundColor Green

# Commit
Write-Host ""
$commitMessage = Read-Host "Enter commit message (default: 'Initial commit: Deep Research app')"
if ([string]::IsNullOrWhiteSpace($commitMessage)) {
    $commitMessage = "Initial commit: Deep Research app"
}

git commit -m "$commitMessage"
Write-Host "✓ Changes committed" -ForegroundColor Green

# Set main branch
Write-Host ""
Write-Host "Setting main branch..." -ForegroundColor Yellow
git branch -M main
Write-Host "✓ Branch set to main" -ForegroundColor Green

# Add remote
Write-Host ""
Write-Host "Adding GitHub remote..." -ForegroundColor Yellow
$remoteUrl = "https://github.com/$username/$repoName.git"
git remote remove origin 2>$null
git remote add origin $remoteUrl
Write-Host "✓ Remote added: $remoteUrl" -ForegroundColor Green

# Instructions for creating repository
Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "NEXT STEPS:" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Go to GitHub and create a new repository:" -ForegroundColor Yellow
Write-Host "   https://github.com/new" -ForegroundColor White
Write-Host ""
Write-Host "2. Repository settings:" -ForegroundColor Yellow
Write-Host "   - Name: $repoName" -ForegroundColor White
Write-Host "   - Description: AI-powered research assistant that automates web research" -ForegroundColor White
Write-Host "   - Visibility: Public or Private (your choice)" -ForegroundColor White
Write-Host "   - DO NOT initialize with README, .gitignore, or license" -ForegroundColor Red
Write-Host ""
Write-Host "3. After creating the repository, press Enter here to push..." -ForegroundColor Yellow
Read-Host

# Push to GitHub
Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "🎉 SUCCESS! Your code is now on GitHub!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Repository: https://github.com/$username/$repoName" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Visit your repository on GitHub" -ForegroundColor White
    Write-Host "2. Add repository description and topics" -ForegroundColor White
    Write-Host "3. Enable GitHub Actions (if prompted)" -ForegroundColor White
    Write-Host "4. Follow DEPLOYMENT.md to deploy to Vercel/Railway" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host ""
    Write-Host "❌ Push failed. Common issues:" -ForegroundColor Red
    Write-Host "1. Repository doesn't exist on GitHub yet" -ForegroundColor White
    Write-Host "2. Authentication failed (may need to set up SSH key or token)" -ForegroundColor White
    Write-Host "3. Network connection issues" -ForegroundColor White
    Write-Host ""
    Write-Host "To push manually later, run: git push -u origin main" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Press Enter to exit..." -ForegroundColor Gray
Read-Host
