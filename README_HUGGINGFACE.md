---
title: Deep Research AI
emoji: 🔎
colorFrom: blue
colorTo: cyan
sdk: gradio
sdk_version: 4.0.0
app_file: deep_research.py
pinned: false
license: mit
tags:
  - AI
  - research
  - openai
  - automation
  - web-search
---

# 🔎 Deep Research - AI-Powered Research Assistant

An intelligent research assistant that automates hours of manual research by planning searches, performing concurrent web queries, and synthesizing findings into comprehensive reports.

## 🎯 What It Does

1. **Analyzes your question** and plans the best search queries
2. **Performs multiple web searches** simultaneously for speed
3. **Synthesizes all findings** into a detailed 5-10 page report
4. **Delivers via email** (optional)

## 💡 Example Queries

- "Compare SendGrid vs Resend for a small SaaS startup"
- "Best free analytics tools for nonprofits"
- "How to implement JWT authentication in React + Spring Boot"

## ⚙️ Configuration Required

This Space requires API keys to function. Please configure in Settings → Variables:

### Required Environment Variables

```
OPENAI_API_KEY=sk-...           # Your OpenAI API key
RESEND_API_KEY=re-...           # Your Resend API key  
RECIPIENT_EMAIL=your@email.com  # Where to receive reports
```

### Optional

```
SENDER_EMAIL=research@your.com  # Custom sender (needs verified Resend domain)
```

## 🔑 Getting API Keys

### OpenAI (Required)
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up/login
3. Create API key
4. Copy the key (starts with `sk-`)

### Resend (Required for Email)
1. Visit [Resend](https://resend.com/api-keys)
2. Sign up for free account
3. Create API key
4. Copy the key (starts with `re-`)

## 💰 Cost

- **OpenAI**: ~$0.02-$0.10 per research session
- **Resend**: Free (100 emails/day)
- **Hugging Face**: Free Space hosting!

## 🚀 Quick Start

1. **Fork this Space** (or duplicate it)
2. **Go to Settings → Variables**
3. **Add the required environment variables** (see above)
4. **Wait for Space to rebuild** (~2 minutes)
5. **Try a research query!**

## 📖 Full Documentation

For local development, deployment options, and contributions:
- [GitHub Repository](https://github.com/timothylewis91/Deep_Research_AI)

## 🏗️ Architecture

```
User Query → Planner Agent → Search Agent (concurrent) → Writer Agent → Email Agent
```

## 🤝 Contributing

Contributions welcome! See the [GitHub repo](https://github.com/timothylewis91/Deep_Research_AI) for guidelines.

## 📄 License

MIT License - Free for personal and commercial use!

---

**Built with**: OpenAI Agents SDK • Gradio • Resend • Python
