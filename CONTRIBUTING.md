# Contributing to Deep Research

Thank you for your interest in contributing to Deep Research! This document provides guidelines and instructions for contributing.

---

## 🤝 Ways to Contribute

### 1. Report Bugs
Found a bug? Please [open an issue](https://github.com/YOUR_USERNAME/deep-research/issues/new) with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)

### 2. Suggest Features
Have an idea? [Open an issue](https://github.com/YOUR_USERNAME/deep-research/issues/new) with:
- Clear description of the feature
- Why it would be useful
- Possible implementation approach (optional)

### 3. Improve Documentation
Documentation improvements are always welcome:
- Fix typos or unclear instructions
- Add examples or use cases
- Translate to other languages
- Add screenshots or diagrams

### 4. Submit Code
Want to fix a bug or implement a feature? Great!

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- Git installed
- A GitHub account
- OpenAI API key (for testing)
- Resend API key (for testing email features)

### Setting Up Development Environment

1. **Fork the repository** on GitHub

2. **Clone your fork**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/deep-research.git
   cd deep-research
   ```

3. **Create a virtual environment**:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create `.env` file**:
   ```bash
   cp .env.example .env
   # Then edit .env with your API keys
   ```

6. **Test the app**:
   ```bash
   python deep_research.py
   ```

---

## 📝 Code Contribution Guidelines

### Before You Start

1. **Check existing issues** - Someone might already be working on it
2. **Open an issue** - Discuss your idea before spending time coding
3. **Get feedback** - Wait for maintainer approval on major changes

### Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/bug-description
   ```

2. **Make your changes**:
   - Write clear, readable code
   - Follow Python PEP 8 style guidelines
   - Add comments for complex logic
   - Keep commits atomic and focused

3. **Test your changes**:
   ```bash
   python deep_research.py
   # Test all affected functionality
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "feat: add feature description"
   # or
   git commit -m "fix: bug description"
   ```

### Commit Message Format

Use conventional commits:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

Examples:
```
feat: add PDF export functionality
fix: resolve email sending timeout issue
docs: improve installation instructions
refactor: simplify search agent logic
```

### Code Style

- **Formatting**: Follow PEP 8
- **Docstrings**: Use clear docstrings for functions
- **Type hints**: Add type hints where appropriate
- **Comments**: Explain "why", not "what"

Example:
```python
def process_search_results(query: str, max_results: int = 10) -> list[SearchResult]:
    """
    Process web search results and return structured data.
    
    Args:
        query: The search query string
        max_results: Maximum number of results to return (default: 10)
        
    Returns:
        List of SearchResult objects containing processed data
    """
    # Implementation here
    pass
```

---

## 🧪 Testing

### Manual Testing

Before submitting a PR, test:
1. **Basic functionality**: Run a simple research query
2. **Edge cases**: Try with very short/long queries
3. **Error handling**: Test with invalid API keys
4. **UI**: Check that all buttons and inputs work
5. **Email**: Verify email delivery (if changed)

### Testing Checklist

- [ ] App launches without errors
- [ ] Research query completes successfully
- [ ] Progress updates display correctly
- [ ] Final report is well-formatted
- [ ] Email sends (if applicable)
- [ ] No console errors
- [ ] Works on different search depths (3, 6, 12)

---

## 📥 Submitting a Pull Request

1. **Push your branch**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request** on GitHub:
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

3. **PR Description Should Include**:
   - What changes you made
   - Why you made them
   - How to test the changes
   - Screenshots (if UI changes)
   - Related issue number (if applicable)

### PR Template Example

```markdown
## Description
Brief description of what this PR does

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing
- Tested with search depth 3, 6, and 12
- Verified email delivery
- Checked error handling

## Screenshots (if applicable)
[Add screenshots here]

## Related Issue
Fixes #123
```

4. **Respond to feedback**:
   - Address review comments promptly
   - Make requested changes
   - Update your PR branch

---

## 🎨 Areas Where We Need Help

### High Priority
- [ ] Comprehensive error handling
- [ ] Unit tests for agent functions
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Performance optimization
- [ ] Better progress indicators

### Features
- [ ] Support for Claude, Gemini models
- [ ] PDF export of reports
- [ ] Research history storage
- [ ] Multi-language support
- [ ] Citation tracking
- [ ] Custom report templates

### Documentation
- [ ] Video tutorials
- [ ] More example use cases
- [ ] API documentation
- [ ] Architecture diagrams
- [ ] Troubleshooting guides

### Community
- [ ] Example research queries
- [ ] Integration guides
- [ ] Blog posts about use cases
- [ ] Translations

---

## 🔒 Security

### Reporting Security Issues

**DO NOT** open a public issue for security vulnerabilities.

Instead:
1. Email the maintainers directly (add email here)
2. Describe the vulnerability
3. Wait for acknowledgment before disclosure

### Security Guidelines

- Never commit API keys or secrets
- Keep dependencies up to date
- Validate all user inputs
- Use environment variables for sensitive data

---

## 📜 Code of Conduct

### Our Standards

We are committed to providing a welcoming and inclusive environment:

**Do:**
- Be respectful and professional
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community

**Don't:**
- Use inappropriate language
- Make personal attacks
- Harass or discriminate
- Share others' private information

### Enforcement

Violations will result in:
1. Warning
2. Temporary ban
3. Permanent ban (for serious violations)

Report violations to: [maintainer email]

---

## 💬 Communication

### Questions?
- **General questions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/deep-research/discussions)
- **Bug reports**: [GitHub Issues](https://github.com/YOUR_USERNAME/deep-research/issues)
- **Feature requests**: [GitHub Issues](https://github.com/YOUR_USERNAME/deep-research/issues)

### Getting Help

Stuck? Here's how to get help:
1. Check the [README.md](README.md)
2. Search [existing issues](https://github.com/YOUR_USERNAME/deep-research/issues)
3. Ask in [Discussions](https://github.com/YOUR_USERNAME/deep-research/discussions)
4. Open a new issue with details

---

## 📚 Resources

### Learning
- [Python Documentation](https://docs.python.org/3/)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
- [Gradio Documentation](https://www.gradio.app/docs/)
- [Async Python Guide](https://realpython.com/async-io-python/)

### Tools
- [Black](https://github.com/psf/black) - Code formatter
- [Pylint](https://pylint.org/) - Code linter
- [MyPy](http://mypy-lang.org/) - Type checker

---

## 🎉 Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Mentioned in release notes
- Credited in the README

Thank you for making Deep Research better! 🙏

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
