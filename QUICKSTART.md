# 🚀 Quick Deployment Guide

This is a **TL;DR** version of the complete deployment process. For detailed instructions, see [DEPLOYMENT.md](DEPLOYMENT.md).

---

## ⚡ Super Quick Start (5 minutes)

### 1. Get API Keys
- OpenAI: https://platform.openai.com/api-keys
- Resend: https://resend.com/api-keys

### 2. Setup Locally
```bash
# Windows
.\start.ps1

# Mac/Linux
chmod +x start.sh
./start.sh
```

The script will:
- Check Python installation
- Create `.env` file if needed
- Install dependencies
- Launch the app

### 3. Edit `.env`
Add your keys:
```bash
OPENAI_API_KEY=sk-your-key-here
RESEND_API_KEY=re-your-key-here
RECIPIENT_EMAIL=your.email@example.com
```

### 4. Run It!
```bash
python deep_research.py
```

---

## 🌐 Deploy to Cloud (10 minutes)

### Hugging Face Spaces (Recommended - Best for Gradio!)

1. **Sign up**: https://huggingface.co/spaces
2. **Click**: "Create new Space"
3. **Settings**:
   - SDK: **Gradio**
   - Hardware: CPU basic (free)
4. **Upload files**:
   - All `.py` files
   - `requirements.txt`
   - `README_HUGGINGFACE.md` (rename to README.md)
5. **Add secrets** (Settings → Variables and secrets):
   - `OPENAI_API_KEY`
   - `RESEND_API_KEY`
   - `RECIPIENT_EMAIL`
6. **Wait 2 minutes** for build
7. **Done!** ✅

**Your URL**: `https://huggingface.co/spaces/YOUR_USERNAME/deep-research`

📖 **Detailed guide**: [DEPLOY_HUGGINGFACE.md](DEPLOY_HUGGINGFACE.md)

### Other Options (If Needed)

**Railway** (good for long tasks):
- Sign up: https://railway.app
- Deploy from GitHub
- Add env vars
- No timeout limits

**Render** (alternative):
- Sign up: https://render.com
- Deploy from GitHub
- Free tier available

⚠️ **Avoid Vercel**: Has 10-60 second timeouts (too short for research tasks)

---

## 📤 Push to GitHub (One-Time Setup)

### Automated Way
```bash
# Windows
.\setup-github.ps1

# Mac/Linux
chmod +x setup-github.sh
./setup-github.sh
```

### Manual Way
```bash
# Initialize Git
git init
git add .
git commit -m "Initial commit: Deep Research app"

# Create repo on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/deep-research.git
git branch -M main
git push -u origin main
```

---

## 🔧 Environment Variables Cheat Sheet

```bash
# Required
OPENAI_API_KEY=sk-...           # From OpenAI Platform
RESEND_API_KEY=re-...           # From Resend
RECIPIENT_EMAIL=your@email.com  # Where to send reports

# Optional
SENDER_EMAIL=research@your.com  # Custom sender (needs verified domain)
OPENAI_BASE_URL=https://...     # Custom OpenAI endpoint
```

---

## 📁 Project Files Overview

```
deep_research/
├── 📄 deep_research.py       ← Main app (run this!)
├── 📄 research_manager.py    ← Orchestrator
├── 📄 planner_agent.py       ← Plans searches
├── 📄 search_agent.py        ← Performs searches
├── 📄 writer_agent.py        ← Writes reports
├── 📄 email_agent.py         ← Sends emails
│
├── 📋 requirements.txt       ← Python dependencies
├── 📋 .env.example          ← Environment template
├── 📋 .gitignore            ← Git ignore rules
│
├── 📖 README.md             ← Full documentation
├── 📖 DEPLOYMENT.md         ← Detailed deployment guide
├── 📖 CONTRIBUTING.md       ← How to contribute
├── 📖 PROJECT_OVERVIEW.md   ← Project summary
│
├── 🔧 start.ps1/sh          ← Quick start scripts
├── 🔧 setup-github.ps1/sh   ← GitHub setup scripts
│
└── 📁 .github/
    └── workflows/
        └── ci.yml           ← GitHub Actions (auto-runs)
```

---

## 🐛 Common Issues & Fixes

### "Module not found"
```bash
pip install -r requirements.txt
```

### "API key missing"
Check your `.env` file has all required keys.

### "Email not sending"
1. Verify `RESEND_API_KEY` is correct
2. Check `RECIPIENT_EMAIL` is set
3. For production, verify your domain on Resend

### "Timeout on Vercel"
Switch to Railway or Render (no timeouts).

---

## 💰 Cost Quick Ref

| Item | Cost |
|------|------|
| OpenAI API | $0.02-$0.10 per research |
| Resend | Free (100 emails/day) |
| Railway | $5 free credit/month |
| Render | Free tier available |
| Vercel | Free tier available |

**Total per research**: ~$0.05

---

## 🎯 Quick Command Reference

```bash
# Local Development
python deep_research.py                    # Run the app
pip install -r requirements.txt           # Install dependencies
pip list                                  # Show installed packages

# Git Operations
git status                                # Check status
git add .                                 # Stage all changes
git commit -m "message"                   # Commit changes
git push                                  # Push to GitHub

# Testing
python -c "import gradio; print('OK')"   # Test Gradio
python -c "import agents; print('OK')"    # Test agents SDK
```

---

## 📞 Need Help?

1. **Read the docs**: [README.md](README.md) | [DEPLOYMENT.md](DEPLOYMENT.md)
2. **Check issues**: https://github.com/YOUR_USERNAME/deep-research/issues
3. **Start discussion**: https://github.com/YOUR_USERNAME/deep-research/discussions
4. **Open new issue**: https://github.com/YOUR_USERNAME/deep-research/issues/new

---

## ✅ Pre-Deployment Checklist

Before deploying to production:

- [ ] API keys obtained (OpenAI + Resend)
- [ ] `.env` file created with all keys
- [ ] Email recipient configured
- [ ] Tested locally with `python deep_research.py`
- [ ] Code pushed to GitHub
- [ ] `.env` file NOT in repository (check!)
- [ ] Deployment platform chosen
- [ ] Environment variables set on platform
- [ ] First test deployment successful
- [ ] (Optional) Custom domain configured
- [ ] (Optional) Resend domain verified

---

**That's it! You're ready to deploy! 🎉**

For more details, see the full documentation in [README.md](README.md) and [DEPLOYMENT.md](DEPLOYMENT.md).
