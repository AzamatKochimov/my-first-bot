# Telegram Bot with Admin Contact System

A simple Telegram bot built with aiogram 2.15 that allows users to contact an admin and receive responses with full multi-language support.

![Python](https://img.shields.io/badge/python-v3.14-blue.svg?logo=python&logoColor=yellow) ![aiogram](https://img.shields.io/badge/aiogram-v2.15-blue.svg?logo=telegram) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

✅ **Multi-language Support** - English, Russian, and Uzbek translations  
✅ **Admin Contact System** - Users send messages to admin via `/send_text`  
✅ **Smart Reply Mapping** - Admin replies to forwarded messages → bot auto-forwards to user  
✅ **Admin Manual Replies** - Fallback `/reply` command for manual message sending  
✅ **Language Selection** - Users choose preferred language on `/start`  
✅ **Content-Rich Replies** - Support for text, photos, documents, and stickers  
✅ **Uzbek Confirmations** - "Xabaringiz Azamat ga jo'natildi, iltimos javobni kuting 😊"

## Commands

| Command | Description | Who |
|---------|-------------|-----|
| `/start` | Start bot & select language | Anyone |
| `/help` | Show available commands | Anyone |
| `/send_text message` | Send message to admin | Anyone |
| `/hello`, `/hi` | Greeting | Anyone |
| `/reply user_id message` | Send message to specific user | Admin |

## Quick Start (Local)

```bash
# Clone and setup
git clone https://github.com/YOUR_USERNAME/aiogram-ppt-ai.git
cd aiogram-ppt-ai

# Create & activate virtual environment
python3 -m venv env
source env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env and add: BOT_TOKEN and ADMIN_ID

# Run
python bot.py
```

## Deploy to Render (24/7 Free Hosting)

See [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) for step-by-step instructions.

## Architecture

```
bot.py                    # Entry point
config/
  └── config.py          # Load .env configuration
src/
  ├── handlers/
  │   └── echo.py        # All commands & message handlers
  ├── states/
  │   └── states.py      # FSM state definitions
  ├── keyboards/
  │   └── keyboards.py   # Inline/reply keyboards
  ├── utils/
  │   └── language.py    # Language & translation utilities
  └── locales/
      ├── en.json        # English translations
      ├── ru.json        # Russian translations
      └── uz.json        # Uzbek translations
```

## How It Works

### User Message Flow
1. User sends `/send_text Hello admin` 
2. Bot forwards to admin: "Message from [User Name] (ID: 123456789): Hello admin"
3. Admin can reply in two ways:
   - **Direct Reply**: Reply to the forwarded message → bot auto-forwards to user
   - **Manual Reply**: `/reply 123456789 Here's your answer`

### Key Components

**Forwarded Message Mapping**: In-memory dictionary tracks which forwarded message belongs to which user, enabling smart auto-forwarding of admin replies.

**Multi-Language System**: JSON-based translations allow easy addition of new languages.

**HTML Parse Mode**: Messages use Telegram's HTML formatting for rich text support.

## Configuration

Create `.env` in project root:

```env
BOT_TOKEN=your_token_from_botfather
ADMIN_ID=your_numeric_telegram_id
```

- Get bot token: Chat [@BotFather](https://t.me/botfather)
- Get numeric ID: Chat [@userinfobot](https://t.me/userinfobot)

## Requirements

- Python 3.14+ (with pre-built wheels for compatibility)
- aiogram 2.15
- python-dotenv 1.2.1

## Technical Notes

- **Polling Mode**: Uses long-polling (simpler than webhooks)
- **In-Memory State**: Forwarded message mapping lost on bot restart
- **Free Tier Behavior**: Render spins down after 15 min inactivity (restarts on message)
- **Content Support**: Text, photos, documents, and stickers in admin replies

## Troubleshooting

**Bot shows "TerminatedByOtherGetUpdates"**
- Another process is using the same bot token
- Either close that process or create a new bot with [@BotFather](https://t.me/botfather)

**HTML parse mode errors**
- Ensure all angle brackets removed from messages (< > characters)
- Use HTML escaping: `&lt;` and `&gt;` if angle brackets needed

**Admin replies not reaching users**
- Verify ADMIN_ID in `.env` matches your numeric Telegram ID
- Check bot logs for error messages

## License
