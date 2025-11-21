# Quick Start Reference

**30-second setup and key commands**

## 🚀 Local Setup (Copy & Paste)

```bash
# 1. Clone
git clone https://github.com/YOUR_USERNAME/aiogram-ppt-ai.git
cd aiogram-ppt-ai

# 2. Setup
python3 -m venv env && source env/bin/activate

# 3. Install
pip install -r requirements.txt

# 4. Configure
cp .env.example .env
# Edit .env and add your BOT_TOKEN and ADMIN_ID

# 5. Run
python bot.py
```

## 📱 Bot Commands

| Command | Usage | Who |
|---------|-------|-----|
| `/start` | Begin & pick language | Everyone |
| `/help` | Show commands | Everyone |
| `/send_text msg` | Send to admin | Everyone |
| `/reply id msg` | Send to user | Admin only |

## ⚙️ Configuration (`.env`)

```env
BOT_TOKEN=your_token_from_botfather
ADMIN_ID=your_numeric_id (from @userinfobot)
```

**Get these**:
- Bot Token: Chat [@BotFather](https://t.me/botfather)
- Admin ID: Chat [@userinfobot](https://t.me/userinfobot)

## 🌐 Deployment to Render (Copy & Paste)

```bash
# 1. Push to GitHub
git add . && git commit -m "Deploy" && git push

# 2. Go to https://render.com
# - Sign in with GitHub
# - New Service → GitHub → Select repo
# - Name: aiogram-bot
# - Branch: main
# - Build: `pip install -r requirements.txt`
# - Start: `python bot.py`
# - Region: Any
# - Plan: Free

# 3. Add environment variables
# - BOT_TOKEN = your_token
# - ADMIN_ID = your_numeric_id

# 4. Deploy
```

See [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) for details.

## 📁 Project Structure

```
bot.py                     ← Main bot
src/handlers/echo.py       ← All commands
config/config.py           ← Configuration
src/locales/               ← Translations (en, ru, uz)
requirements.txt           ← Dependencies
.env                       ← Your secrets (DON'T COMMIT)
.env.example               ← Template (commit this)
```

## 🔥 Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| Bot stops after 1 min | Kill other bot: `pkill -f 'python.*bot.py'` |
| "Invalid token" | Check `.env` has correct BOT_TOKEN |
| Admin doesn't receive messages | Verify ADMIN_ID is your numeric ID |
| "Module not found" | Run: `source env/bin/activate` then `pip install -r requirements.txt` |
| No response to `/start` | Restart bot: `pkill -f 'python.*bot.py'` then `python bot.py` |

## 📝 How It Works

```
User: /send_text hello
  ↓
Bot forwards to admin: "Message from [User]: hello"
  ↓
Admin replies to the forwarded message
  ↓
Bot forwards reply back to user automatically
```

## 🎯 Workflow

**For Users**:
1. `/start` → Pick language
2. `/send_text your message` → Message sent to admin
3. Wait for admin reply → Receive message

**For Admin**:
1. Receive forwarded message from bot
2. Reply to it directly → Sent to user
3. Or use `/reply user_id message`

## 📚 Documentation

- [README.md](README.md) - Overview & features
- [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) - Cloud deployment guide
- [DEVELOPMENT.md](DEVELOPMENT.md) - Developer guide
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common issues
- [CHANGELOG.md](CHANGELOG.md) - Version history

## 🐳 Docker (Optional)

```bash
# Run with Docker
docker-compose up

# Or standalone
docker run -e BOT_TOKEN=your_token -e ADMIN_ID=your_id -d aiogram-bot
```

## 🧪 Test Locally

```bash
# Start bot
python bot.py

# In Telegram:
# 1. Send /start
# 2. Pick language
# 3. Send /send_text hello
# 4. (As admin) Reply to forwarded message
# 5. Check if reply reaches you
```

## ⚡ Quick Commands

```bash
# View configuration
cat .env

# Restart bot
pkill -f 'python.*bot.py' && sleep 1 && python bot.py

# Check Python version
python --version

# Activate environment
source env/bin/activate

# Update dependencies
pip install -r requirements.txt --upgrade

# Run with logging
python bot.py 2>&1 | tee bot.log
```

## ✅ Pre-Deployment Checklist

- [ ] `.env` file created with BOT_TOKEN and ADMIN_ID
- [ ] `python bot.py` runs without errors
- [ ] `/start` command responds
- [ ] `/send_text` command forwards message
- [ ] Admin can reply to forwarded message
- [ ] Files pushed to GitHub (NOT including `.env`)
- [ ] `.env` in `.gitignore`
- [ ] `Procfile` exists with `worker: python bot.py`
- [ ] `requirements.txt` exists with all dependencies

## 🆘 Getting Help

1. **Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)** for your issue
2. **Review logs**: `python bot.py 2>&1 | grep -i error`
3. **Search code**: `grep -r "your_error" src/`
4. **Read [DEVELOPMENT.md](DEVELOPMENT.md)** for architecture

## 📱 Telegram Contacts

- **@BotFather** - Create/manage bots
- **@userinfobot** - Get your numeric ID
- **@botdebug** - Debug bot issues

## 🔗 Useful Links

- [aiogram Docs](https://docs.aiogram.dev/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Render Docs](https://render.com/docs)
- [Python Docs](https://docs.python.org/)

---

**TL;DR**: Clone → Setup → Run → Deploy  
**Python 3.14+ • aiogram 2.15 • Multi-language Support**
