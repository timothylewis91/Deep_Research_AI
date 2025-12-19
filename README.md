# 🔎 Deep Research - AI-Powered Research Assistant

## What Problem Does This Solve?

Ever spent hours researching a topic online, opening dozens of tabs, trying to piece together information from multiple sources? **Deep Research automates this entire process** for you.

Instead of:
- Manually searching Google multiple times
- Reading through countless articles
- Taking notes and synthesizing information
- Writing up your findings

You simply **type your question**, and Deep Research:
1. 🤖 Plans the best search queries to answer your question
2. 🔍 Performs multiple web searches simultaneously
3. 📝 Synthesizes all findings into a comprehensive report
4. 📧 Emails you the final report (optional)

## Who Is This For?

- **Students** researching papers or assignments
- **Entrepreneurs** evaluating business decisions (tools, strategies, markets)
- **Professionals** needing quick but thorough research on technical topics
- **Anyone** who wants to save hours of research time

**No coding experience needed to use it!** Just run the app and use the web interface.

---

## 📚 Quick Links

- **[DEPLOY_HUGGINGFACE.md](DEPLOY_HUGGINGFACE.md)** - Deploy to Hugging Face in 10 min! 🤗⚡
- **[QUICKSTART.md](QUICKSTART.md)** - Local setup in 5 minutes ⚡
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Full deployment guide (all platforms) 🚀
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribute to the project 🤝
- **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)** - Architecture & details 🏗️
- **[CHECKLIST.md](CHECKLIST.md)** - Deployment checklist ✅

---

## ✨ Features

- **AI-Powered Search Planning**: Automatically generates the best search queries for your topic
- **Concurrent Web Searching**: Runs multiple searches at the same time for speed
- **Intelligent Synthesis**: Combines all research into one coherent report (5-10 pages)
- **Live Progress Updates**: Watch in real-time as searches complete
- **Email Delivery**: Get your report sent directly to your email
- **Beautiful Web Interface**: No command line needed - use a simple web form

---

## 🖼️ What It Looks Like

You'll see a web interface where you can:
1. Type your research question (e.g., "Compare SendGrid vs Resend for startups")
2. Choose how deep to research (3-12 searches)
3. Click "Run Research"
4. Watch progress updates stream in real-time
5. Get a comprehensive markdown report

---

## 🚀 Quick Start (Non-Technical Users)

### Step 1: Prerequisites

You need these installed on your computer:
- **Python 3.9+** ([Download here](https://www.python.org/downloads/))
- **Git** ([Download here](https://git-scm.com/downloads))

### Step 2: Get Your API Keys

You'll need **two free API keys**:

#### OpenAI API Key (for AI)
1. Go to [OpenAI Platform](https://platform.openai.com/signup)
2. Sign up for an account
3. Go to [API Keys](https://platform.openai.com/api-keys)
4. Click "Create new secret key"
5. Copy the key (starts with `sk-...`)

#### Resend API Key (for emails)
1. Go to [Resend](https://resend.com/signup)
2. Sign up for a free account
3. Go to [API Keys](https://resend.com/api-keys)
4. Click "Create API Key"
5. Copy the key (starts with `re_...`)

### Step 3: Download the Project

Open your terminal (Command Prompt on Windows, Terminal on Mac) and run:

```bash
# Download the project
git clone https://github.com/YOUR_USERNAME/deep-research.git
cd deep-research
```

### Step 4: Set Up Your Environment

Create a file named `.env` in the project folder and add your API keys:

```bash
OPENAI_API_KEY=sk-your-openai-key-here
RESEND_API_KEY=re-your-resend-key-here
RECIPIENT_EMAIL=your.email@example.com
```

**Important**: Replace the example values with:
- Your actual OpenAI API key
- Your actual Resend API key
- Your email address where you want to receive reports

### Step 5: Install Dependencies

In your terminal, run:

```bash
# Install Python packages
pip install -r requirements.txt
```

### Step 6: Run the App

```bash
python deep_research.py
```

Your web browser will automatically open with the app! 🎉

---

## 📖 How to Use

1. **Enter your research topic** in the text box
   - Example: "Compare SendGrid vs Resend for a small SaaS startup"
   - Example: "Best free analytics tools for nonprofits"

2. **Choose search depth** (optional)
   - Default: 6 searches (balanced)
   - Lower (3-5): Faster, cheaper, less thorough
   - Higher (8-12): Slower, more expensive, very thorough

3. **Click "Run Research"** or press Enter

4. **Watch the progress** as it:
   - Plans search queries
   - Performs web searches
   - Writes the report
   - Sends email (if enabled)

5. **Read your report** right in the app or check your email!

---

## 🏗️ Project Structure

```
deep_research/
├── deep_research.py       # Main app - runs the web interface
├── research_manager.py    # Orchestrates the entire research process
├── planner_agent.py       # AI agent that plans search queries
├── search_agent.py        # AI agent that performs web searches
├── writer_agent.py        # AI agent that writes the final report
├── email_agent.py         # AI agent that sends email
├── requirements.txt       # Python dependencies
├── .env                   # Your API keys (create this!)
└── README.md             # This file
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file with:

```bash
# Required
OPENAI_API_KEY=sk-...           # Your OpenAI API key
RESEND_API_KEY=re-...           # Your Resend API key

# Optional - Advanced
OPENAI_BASE_URL=...             # Custom OpenAI endpoint (if using proxy)
```

### Email Configuration

Configure emails in your `.env` file:

```bash
# Required: Your email to receive reports
RECIPIENT_EMAIL=your.email@example.com

# Optional: Custom sender (requires verified domain)
SENDER_EMAIL=research@yourdomain.com
```

**For production**: [Verify your domain with Resend](https://resend.com/docs/dashboard/domains/introduction) to use a custom sender email.

### Research Depth

In the web interface, adjust the "Search depth" slider:
- **3-5 searches**: Quick overview (~2-3 minutes)
- **6-8 searches**: Balanced depth (~4-6 minutes)
- **9-12 searches**: Very thorough (~8-12 minutes)

---

## 💰 Cost Considerations

This app uses paid APIs, but costs are very low:

| Component | Cost per Research |
|-----------|------------------|
| OpenAI (GPT-4o-mini) | ~$0.02 - $0.10 |
| Resend (email) | Free (100 emails/day) |
| **Total** | **~$0.02 - $0.10** |

A typical research session costs just a few cents!

---

## 🐛 Troubleshooting

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "OPENAI_API_KEY is missing"
Make sure you created the `.env` file with your API key.

### "Email not sending"
1. Check your `RESEND_API_KEY` in `.env`
2. Make sure `RECIPIENT_EMAIL` is set in `.env`
3. For production, verify your domain with Resend and set `SENDER_EMAIL`

### "Web searches timing out"
Increase the timeout in `deep_research.py`:
```python
manager = ResearchManager(
    search_timeout_s=60,  # Increase from 45 to 60
)
```

---

## 🚢 Deploying to Hugging Face

Want to run this on the cloud so you can access it from anywhere?

**🤗 Hugging Face Spaces is the BEST option for Gradio apps!**

- ✅ **FREE hosting** forever
- ✅ **No timeouts** (unlike Vercel)
- ✅ **Made for Gradio**
- ✅ Deploy in **10 minutes**

See **[DEPLOY_HUGGINGFACE.md](DEPLOY_HUGGINGFACE.md)** for step-by-step instructions.

Or see **[DEPLOYMENT.md](DEPLOYMENT.md)** for other platforms (Railway, Render).

---

## 🔒 Security Notes

- **Never commit your `.env` file** to GitHub (it contains your API keys!)
- The `.gitignore` file is configured to exclude it
- For production deployment, use Vercel's environment variables

---

## 🤝 Contributing

Found a bug? Have an idea for improvement?

1. Fork the repository
2. Create a feature branch: `git checkout -b my-feature`
3. Commit your changes: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin my-feature`
5. Submit a pull request

---

## 📄 License

MIT License - feel free to use this for personal or commercial projects!

---

## 🙏 Credits

Built with:
- [OpenAI](https://openai.com) - AI models
- [Gradio](https://gradio.app) - Web interface
- [Resend](https://resend.com) - Email delivery
- [Agents Framework](https://github.com/pydantic/pydantic-ai) - Agent orchestration

---

## 📞 Support

Having trouble? Check:
1. This README's Troubleshooting section
2. [Open an issue](https://github.com/YOUR_USERNAME/deep-research/issues)
3. Review the [DEPLOYMENT.md](DEPLOYMENT.md) guide

---

## 🎯 Roadmap

Future improvements:
- [ ] Support for more AI models (Claude, Gemini)
- [ ] Export reports as PDF
- [ ] Save research history
- [ ] Multi-language support
- [ ] Citation tracking
- [ ] Custom report templates

---

**Ready to save hours on research? Let's get started! 🚀**
