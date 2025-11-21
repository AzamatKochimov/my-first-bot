# Render Deployment Guide for aiogram-ppt-ai Bot

## Step-by-Step Setup

### 1. Prepare Your GitHub Repository
First, push your project to GitHub (if not already):

```bash
cd /Users/azamat/aiogram-ppt-ai

# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Prepare for Render deployment"

# Add remote (replace YOUR_USERNAME and YOUR_REPO)
git remote add origin https://github.com/YOUR_USERNAME/aiogram-ppt-ai.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 2. Create Render Account & Deploy
1. Go to [https://render.com](https://render.com)
2. Sign up with GitHub (easiest option)
3. Click **"New +"** → **"Web Service"**
4. Select your `aiogram-ppt-ai` repository
5. Fill in the deployment settings:

   | Field | Value |
   |-------|-------|
   | **Name** | `aiogram-ppt-ai-bot` (or your choice) |
   | **Environment** | `Python 3` |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `python bot.py` |
   | **Instance Type** | `Free` |

6. Click **"Create Web Service"** (deployment starts automatically)

### 3. Add Environment Variables
1. After deployment starts, go to your service dashboard
2. Click **"Environment"** in the left sidebar
3. Add these environment variables:
   - **BOT_TOKEN**: `your_telegram_bot_token_here` (copy from `.env`)
   - **ADMIN_ID**: `954691736` (or your admin ID)

4. Click **"Save Changes"** → bot automatically redeploys

### 4. Verify Deployment
1. Check the **"Logs"** tab to see if the bot is running
2. Look for: `INFO:__main__:Starting bot`
3. Look for: `INFO:aiogram.dispatcher.dispatcher:Start polling.`

If you see those lines, your bot is running successfully!

### 5. Test the Bot
- Open Telegram
- Send `/start` to your bot
- The bot should respond
- Test `/send_text <message>` to send a message to admin

## Troubleshooting

### Bot keeps restarting?
- Check logs for errors
- Verify `BOT_TOKEN` and `ADMIN_ID` are set correctly in Environment variables
- Make sure your `.env` file is in `.gitignore` (don't commit secrets)

### Bot stops after 15 minutes?
- This is Render's free tier behavior (it spins down after inactivity)
- Your bot will restart when it receives a message
- Consider upgrading to paid tier for true 24/7 uptime

### Logs show "import error"?
- Check that all dependencies in `requirements.txt` are correct
- Verify Python version compatibility (Python 3.8+ required)

## Monitoring & Maintenance

### View Logs
- Go to your service dashboard → **"Logs"** tab
- Scroll to see real-time bot activity

### Update Code
- Push changes to GitHub:
  ```bash
  git add .
  git commit -m "Update bot features"
  git push
  ```
- Render auto-detects and redeploys within ~2 minutes

### Restart Bot
- Dashboard → **"Manual Deploy"** → **"Deploy latest"**

## Free Tier Limitations
- ✅ 750 compute hours/month (covers 24/7)
- ⏸️ Spins down after 15 min inactivity (wakes on next message)
- ✅ Auto-restarts on crashes
- ✅ Auto-deploys on GitHub push

## Next Steps (Optional Upgrades)
- **Paid plan** ($7/month): True 24/7 without spin-down
- **Add logging service**: Monitor errors in production
- **Add database**: Store user data/mappings persistently

Good luck! 🚀
