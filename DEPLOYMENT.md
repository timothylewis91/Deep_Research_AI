# 🚀 Deployment Guide - Deep Research

This guide will help you deploy the Deep Research app using **Hugging Face Spaces** - the easiest and most cost-effective way to deploy Gradio applications!

---

## Why Deploy to Hugging Face Spaces?

- **✅ FREE Hosting**: Community tier is completely free forever
- **✅ Perfect for Gradio**: Built specifically for Gradio apps
- **✅ Zero Configuration**: Works out of the box
- **✅ Easy Secrets Management**: Built-in environment variables
- **✅ Instant Deployment**: Push to deploy automatically
- **✅ Public or Private**: Your choice
- **✅ No Timeouts**: Unlike Vercel, no execution limits

---

## Prerequisites

Before deploying, you need:

1. ✅ A [Hugging Face account](https://huggingface.co/join) (free)
2. ✅ A [GitHub account](https://github.com/signup) (free)
3. ✅ Your OpenAI API key
4. ✅ Your Resend API key

---

## 🎯 Method 1: Direct Hugging Face Deployment (Recommended - 10 minutes)

This is the **easiest and fastest** method!

## 🎯 Method 1: Direct Hugging Face Deployment (Recommended - 10 minutes)

This is the **easiest and fastest** method!

### Step 1: Create a Hugging Face Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Configure your Space:
   - **Owner**: Your username
   - **Space name**: `deep-research` (or your preferred name)
   - **License**: MIT
   - **Select the Space SDK**: Choose **Gradio**
   - **Space hardware**: CPU basic (free) is sufficient
   - **Visibility**: Public or Private (your choice)
4. Click **"Create Space"**

### Step 2: Upload Your Files

You have two options:

#### Option A: Upload via Web Interface (Easiest)

1. In your new Space, click **"Files"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload these files from your local `deep_research` folder:
   - `deep_research.py`
   - `research_manager.py`
   - `planner_agent.py`
   - `search_agent.py`
   - `writer_agent.py`
   - `email_agent.py`
   - `requirements.txt`
4. Upload the special **`README_HUGGINGFACE.md`** and rename it to **`README.md`**
5. Click **"Commit changes to main"**

#### Option B: Use Git (For Developers)

```bash
# Clone your new Space
git clone https://huggingface.co/spaces/YOUR_USERNAME/deep-research
cd deep-research

# Copy files
cp /path/to/deep_research/*.py .
cp /path/to/deep_research/requirements.txt .
cp /path/to/deep_research/README_HUGGINGFACE.md README.md

# Commit and push
git add .
git commit -m "Initial deployment"
git push
```

### Step 3: Configure Environment Variables (CRITICAL!)

1. In your Space, go to **Settings** tab
2. Scroll to **"Variables and secrets"**
3. Click **"New secret"**
4. Add each of these:

| Name | Value | Type |
|------|-------|------|
| `OPENAI_API_KEY` | `sk-your-actual-key` | Secret |
| `RESEND_API_KEY` | `re-your-actual-key` | Secret |
| `RECIPIENT_EMAIL` | `your.email@example.com` | Secret |

**Optional**:
| Name | Value | Type |
|------|-------|------|
| `SENDER_EMAIL` | `research@yourdomain.com` | Secret |

5. **Important**: Select **"Secret"** type (not "Variable") to hide API keys
6. Click **"Save"**

### Step 4: Wait for Build

1. Go back to **"App"** tab
2. Your Space will automatically rebuild (~2-3 minutes)
3. Watch the build logs at the bottom
4. When complete, you'll see "Running" status ✅

### Step 5: Test Your Space!

1. Your app is now live at: `https://huggingface.co/spaces/YOUR_USERNAME/deep-research`
2. Try a research query to test
3. Check if email delivery works

---

## 🐙 Method 2: Deploy from GitHub (Alternative - 15 minutes)

If you already pushed to GitHub, you can link it to Hugging Face.

### Step 1: Push to GitHub First

If you haven't already:

```bash
cd 2_openai/deep_research

# Initialize git
git init
git add .
git commit -m "Initial commit: Deep Research"

# Push to GitHub
git remote add origin https://github.com/timothylewis91/Deep_Research_AI.git
git branch -M main
git push -u origin main
```

### Step 2: Create Hugging Face Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Fill in details (same as Method 1)
4. After creating, go to **Settings** → **"Repository"**

### Step 3: Link to GitHub

1. In Settings, find **"Sync from GitHub"**
2. Connect your GitHub account (if not already connected)
3. Select repository: `timothylewis91/Deep_Research_AI`
4. Select branch: `main`
5. Set path: `2_openai/deep_research` (if in subdirectory) or `.` (if at root)
6. Click **"Sync"**

### Step 4: Configure Secrets (same as Method 1 Step 3)

Add your environment variables as secrets.

### Step 5: Auto-Deploy Setup

Now, every time you push to GitHub, your Space will automatically update! 🎉

---

## 🔧 Customizing Your Space

### Update the Space Card (README)

Edit the `README.md` in your Space to customize:
- Title and emoji
- Description
- Tags
- Example queries

### Change Gradio Theme

In `deep_research.py`, modify the theme:

```python
with gr.Blocks(theme=gr.themes.Soft()) as ui:  # Try: Soft, Default, Glass, Monochrome
    # ...
```

### Make Space Private

1. Go to Settings
2. Change **Visibility** to **Private**
3. Only you (and people you share with) can access it

### Upgrade Hardware (If Needed)

Free tier should be sufficient, but if you need more power:
1. Settings → **"Upgrade hardware"**
2. Choose CPU or GPU tier (~$0.50-$3/hour)
3. Only pay when Space is running

---

## 📊 Monitoring Your Space

### View Logs

1. Go to your Space
2. Scroll to bottom of App tab
3. Click **"View logs"**
4. See real-time output and errors

### Check Usage

1. Go to your profile → **Spaces**
2. See Space status and build history
3. Monitor compute time (if using paid tier)

### Analytics

1. Settings → **"Analytics"**
2. See visitor count and usage stats

---

## 🐛 Troubleshooting Hugging Face Deployment

### "Space is building..."

**Cause**: Initial build takes 2-3 minutes  
**Solution**: Wait. Check logs for progress.

### "Application startup failed"

**Cause**: Missing dependencies or Python errors  
**Solution**: 
1. Check logs for specific error
2. Verify `requirements.txt` is correct
3. Make sure all `.py` files are uploaded

### "API key missing" errors

**Cause**: Environment variables not set  
**Solution**:
1. Go to Settings → Variables and secrets
2. Verify all secrets are added
3. Make sure they're type "Secret" not "Variable"
4. Click "Restart Space"

### "Module 'agents' not found"

**Cause**: Missing dependency in requirements.txt  
**Solution**:
1. Check `requirements.txt` includes `openai-agents`
2. Edit requirements.txt in Space
3. Save and wait for rebuild

### Space is slow

**Cause**: Free tier has limited resources  
**Solution**:
1. Reduce search depth (default to 3-5 instead of 6)
2. Or upgrade to paid CPU tier (~$0.50/hour)

### Email not sending

**Cause**: Wrong API key or recipient email  
**Solution**:
1. Verify `RESEND_API_KEY` in secrets
2. Verify `RECIPIENT_EMAIL` in secrets
3. Check Resend dashboard for errors

---

## 🌐 Custom Domain (Optional)

Want `research.yourdomain.com` instead of the Hugging Face URL?

### Using Hugging Face's Custom Domain

1. Go to Settings → **"Custom domain"**
2. Enter your domain
3. Configure DNS records (provided by HF)
4. Wait for DNS propagation (5-60 minutes)

---

## 💰 Cost Comparison

### Hugging Face Spaces

| Tier | Cost | Best For |
|------|------|----------|
| CPU Basic (free) | $0/month | Personal use, testing |
| CPU Upgrade | ~$0.50/hour | More queries/day |
| GPU T4 | ~$0.60/hour | Heavy usage |

**API Costs** (same regardless):
- OpenAI: $0.02-$0.10 per research
- Resend: Free (100 emails/day)

### Other Platforms (For Reference)

| Platform | Free Tier | Pros | Cons |
|----------|-----------|------|------|
| **Hugging Face** | ✅ Generous | Made for Gradio, no timeouts | N/A |
| Railway | $5 credit | No limits | Must add payment |
| Render | ✅ Limited | Easy | Long cold starts |
| Vercel | ✅ With limits | Fast | 10-60s timeouts ❌ |

**Verdict**: Hugging Face is the best choice for this Gradio app! 🏆

---

### 3.2 Add Environment Variables

This is the **most important step**! Click "Environment Variables" and add:

| Name | Value |
|------|-------|
| `OPENAI_API_KEY` | `sk-your-actual-openai-key` |
| `RESEND_API_KEY` | `re-your-actual-resend-key` |
| `RECIPIENT_EMAIL` | `your.email@example.com` |
| `SENDER_EMAIL` | `research@yourdomain.com` (optional) |

**Important Notes**:
- Use your REAL API keys and email (not the examples)
- `RECIPIENT_EMAIL` is required for email functionality
- `SENDER_EMAIL` is optional (defaults to `onboarding@resend.dev`)
- Click "Add" after each one
- Select "All" environments (Production, Preview, Development)

### 3.3 Deploy!

1. Click "Deploy"
2. Wait 1-3 minutes while Vercel builds and deploys
3. 🎉 You'll see "Congratulations!" when done

---

## Step 4: Test Your Deployment

### 4.1 Access Your App

Vercel gives you a URL like:
```
https://deep-research-abc123.vercel.app
```

1. Click the URL
2. Your Deep Research app should load!
3. Try running a research query

### 4.2 Troubleshooting

If something doesn't work:

**"Module not found" error**:
- Make sure `requirements.txt` is in your repository
- Check Vercel deployment logs

**"API key missing" error**:
- Go to Vercel Dashboard → Your Project → Settings → Environment Variables
- Verify your keys are entered correctly
- Redeploy: Click "Deployments" → Latest deployment → "..." → "Redeploy"

**App won't load**:
- Check deployment logs in Vercel dashboard
- Ensure all Python files are committed to GitHub

---

## Step 5: Important Considerations for Vercel

### 5.1 Serverless Functions Have Limits

Vercel runs Python as serverless functions with these limits:

- **Free Tier**: 10-second timeout
- **Hobby Tier**: 10-second timeout
- **Pro Tier**: 60-second timeout

**Problem**: Deep Research can take 2-10 minutes to complete!

### 5.2 Recommended Solutions

#### Option A: Use for Quick Research Only
- Set search depth to 3-5 (faster)
- Disable email sending
- Accept that some queries might timeout

#### Option B: Deploy to a Different Platform

For long-running tasks, consider:

**Railway.app** (Recommended):
- Supports long-running processes
- Free tier available
- Similar to Vercel but for persistent apps

**Render.com**:
- Free tier with 15-minute timeouts
- Easy to deploy Python apps

**Heroku**:
- Classic platform for Python apps
- No timeout limits on paid plans

#### Option C: Run Locally

The simplest solution for personal use:
```bash
python deep_research.py
```

Access locally at `http://localhost:7860`

---

## Alternative: Deploy to Railway (Recommended)

Railway is better suited for this app because it supports long-running processes.

### Railway Deployment Steps

1. **Sign up** at [Railway.app](https://railway.app)

2. **Create a new project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your `deep-research` repository

3. **Add Environment Variables**:
   - Go to your project → Variables
   - Add `OPENAI_API_KEY`
   - Add `RESEND_API_KEY`
   - Add `RECIPIENT_EMAIL`
   - Add `SENDER_EMAIL` (optional)

4. **Configure Settings**:
   - Railway auto-detects Python
   - Start command: `python deep_research.py`

5. **Deploy**:
   - Railway will build and deploy
   - You'll get a public URL

---

## Alternative: Deploy to Render

### Render Deployment Steps

1. **Sign up** at [Render.com](https://render.com)

2. **Create a new Web Service**:
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Choose your `deep-research` repository

3. **Configure**:
   - **Name**: deep-research
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python deep_research.py`

4. **Add Environment Variables**:
   - Scroll down to "Environment Variables"
   - Add `OPENAI_API_KEY`
   - Add `RESEND_API_KEY`
   - Add `RECIPIENT_EMAIL`
   - Add `SENDER_EMAIL` (optional)

5. **Create Web Service**:
   - Select "Free" plan
   - Click "Create Web Service"
   - Wait for deployment

---

## Step 6: Custom Domain (Optional)

Want `research.yourdomain.com` instead of a Vercel/Railway URL?

### On Vercel:

1. Go to your project → Settings → Domains
2. Click "Add"
3. Enter your domain
4. Follow DNS configuration instructions
5. Wait for DNS propagation (5-60 minutes)

### On Railway/Render:

Similar process - check their documentation for custom domains.

---

## 🔒 Security Best Practices

### Never Expose API Keys

- ✅ Use environment variables in Vercel/Railway/Render
- ✅ Keep `.env` in `.gitignore`
- ❌ Never commit API keys to GitHub
- ❌ Never hardcode keys in source code

### Verify Email Domain

For production email delivery:

1. Go to [Resend Dashboard](https://resend.com/domains)
2. Click "Add Domain"
3. Add your domain (e.g., `yourdomain.com`)
4. Configure DNS records as shown
5. Wait for verification (usually instant)
6. Update your `.env` or deployment environment variables:
   ```bash
   SENDER_EMAIL=research@yourdomain.com
   RECIPIENT_EMAIL=your.email@example.com
   ```

**Note**: Using the default `onboarding@resend.dev` sender works for testing but may have deliverability issues in production.

### Rate Limiting

Consider adding rate limiting to prevent abuse:
- Use Vercel's built-in rate limiting
- Or implement in code with libraries like `slowapi`

---

## 💰 Cost Considerations

### Vercel Pricing

- **Free Tier**: Good for testing, has timeout limits
- **Pro ($20/mo)**: 60-second timeouts, better for production

### Railway Pricing

- **Free Tier**: $5 free credit/month
- **Developer ($5/mo)**: 500 hours execution time

### Render Pricing

- **Free Tier**: Good for hobby projects
- **Starter ($7/mo)**: Better performance

### API Costs (Same Regardless of Deployment)

- OpenAI: ~$0.02-$0.10 per research
- Resend: Free (100 emails/day)

---

## 🐛 Common Deployment Issues

### Issue: "Build Failed"

**Solution**: Check that `requirements.txt` is correct and all dependencies are listed.

### Issue: "Application Error"

**Solution**: Check deployment logs for specific errors. Usually missing environment variables.

### Issue: "Page Not Found"

**Solution**: Ensure your start command is correct (`python deep_research.py`).

### Issue: "Request Timeout"

**Solution**: This is expected for long research tasks on Vercel. Switch to Railway or Render.

### Issue: "Import Error: agents module not found"

**Solution**: The `agents` module might be a custom framework. You may need to:
1. Check if it's part of the parent project
2. Install it separately if it's a package
3. Include it in your repository

---

## 📊 Monitoring Your Deployment

### View Logs

**Vercel**: Dashboard → Your Project → Deployments → Click deployment → "View Function Logs"

**Railway**: Dashboard → Your Project → "View Logs"

**Render**: Dashboard → Your Service → "Logs"

### Monitor Usage

- **OpenAI**: [Platform Usage](https://platform.openai.com/usage)
- **Resend**: [Dashboard](https://resend.com/dashboard)
- **Hosting**: Check your platform's dashboard

---

## 🔄 Updating Your Deployment

After making changes to your code:

```bash
# Commit changes
git add .
git commit -m "Update: description of changes"

# Push to GitHub
git push

# Vercel/Railway/Render will auto-deploy!
```

Most platforms automatically redeploy when you push to GitHub. 🎉

---

## 📞 Getting Help

- **Vercel**: [Documentation](https://vercel.com/docs)
- **Railway**: [Documentation](https://docs.railway.app)
- **Render**: [Documentation](https://render.com/docs)
- **Project Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/deep-research/issues)

---

## ✅ Deployment Checklist

Before going live:

- [ ] API keys added to environment variables
- [ ] Email recipient updated in `email_agent.py`
- [ ] Resend domain verified (for production)
- [ ] `.env` file NOT in GitHub repository
- [ ] Tested deployment with a simple query
- [ ] Monitored logs for errors
- [ ] Checked API usage/costs
- [ ] (Optional) Custom domain configured
- [ ] (Optional) Rate limiting enabled

---

**You're ready to deploy! Choose the platform that best fits your needs and budget. 🚀**
