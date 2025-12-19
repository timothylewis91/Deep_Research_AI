# 🚀 Hugging Face Deployment - Quick Guide

The **easiest way** to deploy Deep Research is using Hugging Face Spaces!

---

## ✅ Why Hugging Face?

- **FREE forever** (Community tier)
- **Made for Gradio** apps
- **No timeouts** (unlike Vercel)
- **Easy secrets management**
- **Deploy in 10 minutes**

---

## 🚀 Quick Deployment (10 Minutes)

### Step 1: Create Space (2 min)

1. Go to https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Settings:
   - Name: `deep-research`
   - SDK: **Gradio**
   - Hardware: CPU basic (free)
   - Visibility: Public or Private
4. Click **"Create Space"**

### Step 2: Upload Files (3 min)

Click **"Files"** → **"Upload files"** and upload:
- `deep_research.py`
- `research_manager.py`
- `planner_agent.py`
- `search_agent.py`
- `writer_agent.py`
- `email_agent.py`
- `requirements.txt`

**Important**: Upload `README_HUGGINGFACE.md` and rename it to `README.md`

### Step 3: Add Secrets (3 min)

Go to **Settings** → **"Variables and secrets"** → **"New secret"**

Add these as **Secrets** (not Variables):

```
OPENAI_API_KEY = sk-your-key-here
RESEND_API_KEY = re-your-key-here
RECIPIENT_EMAIL = your.email@example.com
```

Optional:
```
SENDER_EMAIL = research@yourdomain.com
```

### Step 4: Wait for Build (2 min)

- Go to **"App"** tab
- Watch build logs
- When you see "Running" ✅ you're done!

### Step 5: Test! 

Your app is live at:
```
https://huggingface.co/spaces/YOUR_USERNAME/deep-research
```

Try a research query! 🎉

---

## 🔧 Alternative: Deploy from GitHub

Already pushed to GitHub? Link it!

### Steps:

1. Create Space (same as above)
2. Go to **Settings** → **"Sync from GitHub"**
3. Connect your GitHub account
4. Select repo: `timothylewis91/Deep_Research_AI`
5. Set path: `2_openai/deep_research` (or `.` if at root)
6. Click **"Sync"**
7. Add secrets (same as above)

Now every GitHub push auto-deploys! 🚀

---

## 🐛 Troubleshooting

### "Application startup failed"
- Check build logs for errors
- Verify all files uploaded
- Make sure `requirements.txt` is correct

### "API key missing"
- Go to Settings → Variables and secrets
- Check secrets are added as type "Secret"
- Click "Restart Space"

### "Module 'agents' not found"
- Edit `requirements.txt`
- Make sure it includes: `openai-agents>=0.1.0`
- Wait for rebuild

### Email not sending
- Verify `RESEND_API_KEY` secret
- Verify `RECIPIENT_EMAIL` secret
- Check Resend dashboard for errors

---

## 💰 Cost

- **Hugging Face**: FREE (Community CPU)
- **OpenAI API**: ~$0.02-$0.10 per research  
- **Resend**: FREE (100 emails/day)

**Total**: ~$0.05 per research session!

---

## 🔒 Security

✅ Use "Secrets" (not "Variables") in Hugging Face  
✅ Never commit `.env` to GitHub  
✅ API keys are hidden in Hugging Face UI  

---

## 📊 After Deployment

### Monitor
- View logs: Scroll to bottom of App tab
- Check usage: Settings → Analytics

### Update
- Edit files directly in HF, or
- Push to GitHub (if synced)
- Auto-rebuilds!

### Share
Your Space URL:
```
https://huggingface.co/spaces/YOUR_USERNAME/deep-research
```

---

## ✅ Checklist

- [ ] Space created
- [ ] All files uploaded
- [ ] README.md updated
- [ ] Secrets added (OPENAI, RESEND, EMAIL)
- [ ] Build completed
- [ ] Tested research query
- [ ] Email works
- [ ] Shared URL!

---

**That's it! You're live on Hugging Face! 🎉**

For more details, see [DEPLOYMENT.md](DEPLOYMENT.md)
