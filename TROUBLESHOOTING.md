# Troubleshooting Guide

Common issues and their solutions when running the Telegram bot.

## Installation & Setup Issues

### Issue: "Python 3.14: No module named 'aiogram'"

**Symptoms**:
```
ModuleNotFoundError: No module named 'aiogram'
```

**Cause**: Missing dependencies or wrong Python environment

**Solution**:

1. Verify you're using the correct Python:
```bash
which python  # Should show path to env/bin/python
python --version  # Should show Python 3.14.x
```

2. Reinstall dependencies:
```bash
source env/bin/activate
pip install -r requirements.txt
```

3. If still failing, use pre-built wheels flag:
```bash
pip install --only-binary :all: aiogram==2.15
```

---

### Issue: ".env file not found"

**Symptoms**:
```
Error loading configuration
BOT_TOKEN not found
```

**Cause**: Missing or incorrectly named `.env` file

**Solution**:

1. Create `.env` from template:
```bash
cp .env.example .env
```

2. Edit and add your values:
```bash
nano .env
# Add:
# BOT_TOKEN=your_token_here
# ADMIN_ID=your_numeric_id
```

3. Verify it exists:
```bash
ls -la .env
cat .env  # Should show your token and admin ID
```

---

### Issue: "Failed to decode JSON from response"

**Symptoms**:
```
Failed to parse response
aiohttp.ClientError: Invalid response
```

**Cause**: Network issue or invalid bot token

**Solution**:

1. Verify token is correct:
```bash
cat .env | grep BOT_TOKEN
# Should be: BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
```

2. Test connectivity:
```bash
curl -s https://api.telegram.org/bot{YOUR_TOKEN}/getMe | python -m json.tool
```

3. If token is wrong, create new one:
   - Chat [@BotFather](https://t.me/botfather)
   - `/revoke` to invalidate old token
   - `/start` to create new bot

---

## Bot Runtime Issues

### Issue: "TerminatedByOtherGetUpdates" (Bot stops after ~1 min)

**Symptoms**:
```
Bot starts, processes messages, then stops with:
TerminatedByOtherGetUpdates error
```

**Cause**: Another process/session using same bot token

**Solution**:

**Option 1 - Kill other processes**:
```bash
# Find Python processes running bot
ps aux | grep "python.*bot.py"

# Kill all bot processes
pkill -f "python.*bot.py"

# Wait 2 seconds
sleep 2

# Restart bot
python bot.py
```

**Option 2 - Create new bot token**:
1. Chat [@BotFather](https://t.me/botfather)
2. `/mybot` to select bot
3. `/revoke` to revoke current token
4. `/start` to create new bot
5. Update `.env` with new token
6. Restart bot

**Option 3 - Close other terminals**:
- Check if bot running in other terminal/VS Code window
- Close those instances first

---

### Issue: Bot runs but doesn't respond to messages

**Symptoms**:
- Bot starts successfully
- Send `/start` command
- No response from bot
- No error messages in logs

**Cause**: Various possibilities - check each:

**Solution**:

1. **Verify ADMIN_ID is correct**:
```bash
# You should get the bot's own ID
curl -s "https://api.telegram.org/bot{YOUR_TOKEN}/getMe" | python -m json.tool

# Get your user ID - send @userinfobot a message
# It will tell you your numeric ID
# Compare with ADMIN_ID in .env
cat .env | grep ADMIN_ID
```

2. **Check handler registration**:
```bash
python bot.py 2>&1 | head -20
# Should see: "Registering handlers" or similar
```

3. **Verify command routing**:
```bash
# Edit src/handlers/echo.py
# Add debug print at start of cmd_start():
print("DEBUG: /start received")

# Restart bot and send /start
python bot.py
```

4. **Check polling is active**:
```bash
# In bot.py, verify:
# dispatcher.start_polling() is called
# Should see "Listening for updates..." in console
```

---

### Issue: Admin doesn't receive user messages

**Symptoms**:
- User sends `/send_text hello`
- User gets confirmation message
- Admin doesn't see the forwarded message

**Cause**: ADMIN_ID mismatch

**Solution**:

1. **Get your correct numeric ID**:
   - Send any message to [@userinfobot](https://t.me/userinfobot)
   - Bot will reply with your numeric ID (should be 9-10 digits)
   - Copy the number (just the digits, e.g., 123456789)

2. **Update .env**:
```bash
nano .env
# Change ADMIN_ID to your number (no @ symbol!)
# ADMIN_ID=123456789
```

3. **Restart bot**:
```bash
python bot.py
```

4. **Test**:
   - Send `/send_text test` as regular user
   - Check if you (admin) receive the message

---

### Issue: "Xabaringiz Azamat ga jo'natildi" message shows, but user gets error

**Symptoms**:
- User sees confirmation message in Uzbek
- But user complains message wasn't delivered
- Admin doesn't see it

**Cause**: Forwarded message creation failed (likely permissions)

**Solution**:

1. **Verify bot can send messages to admin**:
```bash
# Manually test by sending message to admin from bot:
# Edit bot.py and add temporary test code:
await bot.send_message(admin_id, "Bot test message")

# Then restart and check if you receive it
```

2. **Check if user has privacy mode enabled**:
   - Ask user to check Telegram Settings
   - Ensure they haven't disabled bots from sending to their chat

3. **Verify HTML parse mode**:
```bash
# Check your forwarded message has no angle brackets
# If it does, bot will error on sending

# In src/handlers/echo.py, verify message text doesn't have < or >
```

---

### Issue: HTML Parse Mode errors (message not sent)

**Symptoms**:
```
Error: Bad Request: can't parse entities
```

**Cause**: Message contains angle brackets `< >` with HTML parse mode

**Solution**:

The bot uses `parse_mode=HTML` for formatting. Remove these from messages:

**Bad**:
```python
text = "Type: <user_id> message"  # ❌ Will error
```

**Good**:
```python
text = "Type: user_id message"  # ✅ Will work
# Or escape if you need angle brackets:
text = "Type: &lt;user_id&gt; message"  # ✅ Will display as <user_id>
```

**Fix**:
1. Search for angle brackets in handlers:
```bash
grep -n "<\|>" src/handlers/echo.py
```

2. Remove them or escape them
3. Restart bot

---

## Deployment Issues (Render)

### Issue: "Deployment failed"

**Symptoms**:
- Push to GitHub succeeds
- Render build fails
- Logs show error

**Solution**:

1. **Check Render deployment logs**:
   - Render Dashboard → Select Service
   - View Logs tab
   - Look for error messages

2. **Common issues**:
   - Missing `requirements.txt` → Create one
   - Wrong Python version → Ensure 3.11+ in Render
   - Missing environment variables → Set BOT_TOKEN and ADMIN_ID
   - Invalid Procfile → Check syntax

3. **Verify files exist**:
```bash
ls -la Procfile requirements.txt .env.example
# Should all exist
```

4. **Test locally first**:
```bash
python bot.py
# Must work locally before deploying
```

---

### Issue: "Bot running on Render but stops after 15 minutes"

**Symptoms**:
- Deployment successful
- Bot responds for ~15 minutes
- Then becomes unresponsive
- Restarts when you send a message (~30 sec delay)

**Cause**: Render free tier spins down inactive services

**Solution**:

**Option 1 - Accept the limitation** (Free tier):
- This is expected behavior on free Render tier
- Bot will wake up automatically when you send a message
- Delay is usually 20-60 seconds

**Option 2 - Upgrade to paid tier**:
- Render Dashboard → Select service → Settings
- Change from "Free" to "Starter" ($7/month)
- Will have true 24/7 uptime

**Option 3 - Use uptime monitoring** (Workaround):
```bash
# Monitor your bot endpoint every 10 minutes
# Services like uptimerobot.com can do this for free
# Just ping your bot endpoint: https://api.telegram.org/bot{TOKEN}/getMe
```

---

### Issue: "Bot running, but messages slow to deliver"

**Symptoms**:
- Bot responds but with 1+ second delay
- Especially after period of inactivity
- Consistent on Render

**Cause**: Polling-based message handling + potential container spin-down

**Solution**:

1. **Accept expected delay**: Polling naturally has more latency than webhooks
   - Long-polling typical latency: 0.5-2 seconds
   - This is normal behavior

2. **Upgrade Render tier**: Reduces spin-down delays
   - Free tier: 30+ second cold start
   - Starter tier: Immediate response

3. **Consider webhooks**: (Future enhancement)
   - Would reduce latency to <200ms
   - Requires more complex setup with HTTPS

---

## Command & Feature Issues

### Issue: `/send_text` command not found

**Symptoms**:
- User types `/send_text hello`
- Telegram shows "command not recognized"

**Cause**: Bot commands not registered with BotFather

**Solution**:

1. **Register commands with BotFather**:
   - Chat [@BotFather](https://t.me/botfather)
   - Select your bot with `/mybots`
   - Click "Edit Commands"
   - Add:
   ```
   start - Start the bot
   help - Show help information
   send_text - Send message to admin
   hello - Say hello
   hi - Say hi
   ```

2. **Refresh Telegram**:
   - Close and reopen Telegram app
   - Try again

---

### Issue: Language selection not working

**Symptoms**:
- `/start` shows language buttons
- Clicking buttons does nothing
- Bot not switching language

**Cause**: Callback handler not registered

**Solution**:

1. **Check handler exists**:
```bash
grep -n "lang_" src/handlers/echo.py
# Should see: @dp.callback_query_handler(lambda c: c.data.startswith('lang_'))
```

2. **Verify handler is registered**:
```bash
python -c "from src.handlers import echo; print('Handler loaded')"
```

3. **Check error logs**:
```bash
python bot.py 2>&1 | grep -i "callback\|handler"
```

---

### Issue: Admin reply forwarding not working

**Symptoms**:
- Admin replies to forwarded message
- User doesn't receive the reply
- No error messages

**Cause**: `forwarded_map` mapping lost or corrupted

**Solution**:

1. **Verify mapping is created**:
   - Edit `src/handlers/echo.py`
   - Add debug print in `cmd_send_text()`:
   ```python
   print(f"DEBUG: forwarded_map now has {len(forwarded_map)} entries")
   ```
   - Restart and test

2. **Check message ID**:
   - The forwarded message ID must match in the mapping
   - If admin restarts bot, mapping is lost

3. **Current limitation**:
   - In-memory mapping lost on bot restart
   - For production, use Redis or database

---

## Configuration Issues

### Issue: Changes to `.env` not taking effect

**Symptoms**:
- Edit `.env` file
- Restart bot
- Changes not applied

**Cause**: Python still using cached module

**Solution**:

1. **Force reload dotenv**:
```bash
# Delete Python cache
find . -type d -name __pycache__ -exec rm -rf {} +

# Restart bot
python bot.py
```

2. **Verify .env is in root**:
```bash
pwd  # Should be in /Users/azamat/aiogram-ppt-ai
ls .env  # File should exist here
```

3. **Check file permissions**:
```bash
ls -la .env
# Should show: -rw-r--r-- (readable)
```

---

## Debug Mode

### Enable debug logging

Add this to `bot.py` before `dispatcher.start_polling()`:

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

Then run:
```bash
python bot.py 2>&1 | tee debug.log
```

This will save all debug output to `debug.log` for analysis.

---

## Getting Help

1. **Check logs first**:
```bash
python bot.py 2>&1 | head -50
```

2. **Test locally**:
```bash
# Try reproducing issue locally before escalating
python bot.py
# Send test message via Telegram
```

3. **Review code**:
```bash
# Check specific handler for issues
grep -A 10 "cmd_send_text" src/handlers/echo.py
```

4. **Consult documentation**:
   - See [README.md](README.md) for overview
   - See [DEVELOPMENT.md](DEVELOPMENT.md) for architecture
   - See [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) for deployment

5. **Check aiogram docs**:
   - [aiogram 2.15 Documentation](https://docs.aiogram.dev/en/latest/)
   - [Telegram Bot API Reference](https://core.telegram.org/bots/api)

---

## Quick Reference

### File Locations
```
.env                      ← Your configuration
src/handlers/echo.py      ← All command handlers
src/locales/*.json        ← Translations
config/config.py          ← Configuration loading
bot.py                    ← Entry point
```

### Useful Commands
```bash
# Start bot
python bot.py

# Kill bot (if stuck)
pkill -f "python.*bot.py"

# Check configuration
cat .env

# Test Python imports
python -c "from src.handlers import echo; print('OK')"

# View logs (with timestamps)
python bot.py 2>&1 | tee run.log

# Search for errors
grep -i error run.log
```

### Common Fixes
```bash
# Most issues resolved by:
1. Updating .env file
2. Killing and restarting bot
3. Checking Python environment
4. Reviewing error logs
```

---

**Last Updated**: 2024-11-21  
**For Issues**: Open GitHub issue or review [DEVELOPMENT.md](DEVELOPMENT.md)
