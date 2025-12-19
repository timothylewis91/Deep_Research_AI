# Project Overview: Deep Research

## What is Deep Research?

Deep Research is an **AI-powered automated research assistant** that saves hours of manual web research by intelligently planning, executing, and synthesizing information from multiple web sources into comprehensive reports.

## The Problem It Solves

Traditional research is time-consuming and tedious:
- Opening dozens of browser tabs
- Manually searching multiple times
- Reading through countless articles
- Taking notes from different sources
- Synthesizing everything into a coherent summary

**Deep Research automates this entire workflow.**

## How It Works

1. **User Input**: You type a research question (e.g., "Compare email services for startups")

2. **AI Planning**: The Planner Agent analyzes your question and generates 6-12 targeted search queries

3. **Concurrent Searching**: The Search Agent performs all searches simultaneously (fast!)

4. **Intelligent Synthesis**: The Writer Agent combines all findings into a detailed 5-10 page report

5. **Delivery**: The Email Agent sends you the final report (optional)

## Technology Stack

- **Gradio**: Beautiful web interface (no coding needed to use!)
- **OpenAI Agents SDK**: AI agent orchestration
- **GPT-4o-mini**: Fast, cost-effective AI model
- **Resend**: Reliable email delivery
- **Python 3.9+**: Backend infrastructure

## Target Users

### Primary Users
- **Students**: Research papers, assignments, topic exploration
- **Entrepreneurs**: Market research, tool comparisons, business decisions
- **Professionals**: Technical deep-dives, industry trends, competitive analysis

### User Experience Level
- **Beginners**: Use the web interface (no coding required)
- **Developers**: Can customize agents, add features, integrate with other tools
- **Tech-savvy users**: Can deploy to cloud, configure advanced settings

## Use Cases

### Education
- "Explain quantum entanglement with real-world examples"
- "Compare different theories on climate change solutions"

### Business
- "Best CRM systems for a 5-person startup (price, features, ease)"
- "How to implement GDPR compliance for a SaaS product"

### Technology
- "Compare React vs Vue vs Svelte for a new project"
- "Best practices for securing a REST API in 2025"

### Personal
- "Best budget-friendly travel destinations in Southeast Asia"
- "How to start investing with $1000"

## Cost & Performance

### Typical Research Session
- **Time**: 2-10 minutes (depending on depth)
- **Cost**: $0.02 - $0.10 (OpenAI API)
- **Searches**: 6-12 concurrent web searches
- **Output**: 1000-2000 word detailed report

### Cost Breakdown
- OpenAI (GPT-4o-mini): ~$0.02-$0.10 per session
- Resend (email): Free (100 emails/day)
- **Total**: Less than $0.10 per research

Compare to:
- Manual research: 1-3 hours of your time
- Hiring a researcher: $50-$200
- AI-powered tools like Perplexity Pro: $20/month

## Key Features

### For Users
- ✅ Simple web interface - no coding needed
- ✅ Real-time progress updates
- ✅ Customizable search depth (3-12 searches)
- ✅ Email delivery of reports
- ✅ Markdown-formatted output
- ✅ Example queries to get started

### For Developers
- ✅ Modular agent architecture
- ✅ Easy to extend and customize
- ✅ Async/await for performance
- ✅ Structured output with Pydantic
- ✅ Configurable timeouts and retries
- ✅ Comprehensive error handling

## Architecture

### Agent System
```
User Query
    ↓
Planner Agent (generates search queries)
    ↓
Search Agent (performs concurrent web searches)
    ↓
Writer Agent (synthesizes report)
    ↓
Email Agent (delivers report)
```

### File Structure
- `deep_research.py`: Gradio UI entry point
- `research_manager.py`: Orchestrates the entire pipeline
- `planner_agent.py`: AI agent for search planning
- `search_agent.py`: AI agent for web searching
- `writer_agent.py`: AI agent for report writing
- `email_agent.py`: AI agent for email delivery

## Deployment Options

1. **Local**: Run on your computer (simplest)
2. **Railway**: Best for cloud deployment (long-running tasks)
3. **Render**: Alternative cloud option
4. **Vercel**: Quick deployment but has timeout limits

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## Security & Privacy

- ✅ API keys stored in `.env` (never committed to Git)
- ✅ Environment variables for production deployments
- ✅ No data stored permanently (queries are processed in real-time)
- ✅ HTTPS by default on cloud deployments

## Future Improvements

Potential enhancements:
- Support for more AI models (Claude, Gemini, local models)
- PDF export of reports
- Research history and search
- Multi-language support
- Citation tracking with sources
- Custom report templates
- Collaborative research (multiple users)
- API for programmatic access

## Comparison to Alternatives

| Feature | Deep Research | Perplexity | Google | ChatGPT |
|---------|--------------|------------|--------|---------|
| Automated multi-search | ✅ | ✅ | ❌ | ❌ |
| Detailed reports | ✅ | ⚠️ | ❌ | ⚠️ |
| Cost | $0.02-0.10 | $20/mo | Free | $20/mo |
| Customizable | ✅ | ❌ | ❌ | ❌ |
| Self-hosted | ✅ | ❌ | ❌ | ❌ |
| Email delivery | ✅ | ❌ | ❌ | ❌ |

## Getting Started

1. **Quick Start**: See [README.md](README.md)
2. **Deployment**: See [DEPLOYMENT.md](DEPLOYMENT.md)
3. **Run Locally**:
   ```bash
   # Windows
   .\start.ps1
   
   # Mac/Linux
   ./start.sh
   ```

## License

MIT License - Free for personal and commercial use!

## Support

- **Documentation**: [README.md](README.md)
- **Deployment Guide**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

---

**Ready to save hours on research? Get started now! 🚀**
