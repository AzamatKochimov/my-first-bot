# Development Guide

This guide helps contributors understand the project structure and how to extend it.

## Project Structure

```
aiogram-ppt-ai/
├── bot.py                      # Main bot entry point
├── main.py                     # Legacy (not used)
├── config/
│   ├── __init__.py
│   ├── base.py                # Configuration utilities
│   └── config.py              # Load config from .env
├── src/
│   ├── handlers/
│   │   ├── __init__.py
│   │   └── echo.py            # All command/message handlers
│   ├── states/
│   │   ├── __init__.py
│   │   └── states.py          # FSM state definitions
│   ├── keyboards/
│   │   ├── __init__.py
│   │   └── keyboards.py       # Inline/reply keyboards
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py          # Pydantic models
│   ├── filters/
│   │   ├── __init__.py
│   │   └── filters.py         # Custom message filters
│   ├── lexicon/
│   │   ├── __init__.py
│   │   ├── lexicon_en.py      # English strings (legacy)
│   │   └── lexicon_ru.py      # Russian strings (legacy)
│   ├── services/
│   │   └── __init__.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── language.py        # Multi-language & translations
│   │   ├── openai_client.py   # (Deprecated - removed from bot logic)
│   │   └── pptx_generator.py  # (Unused - kept for reference)
│   ├── locales/
│   │   ├── en.json            # English translations
│   │   ├── ru.json            # Russian translations
│   │   └── uz.json            # Uzbek translations
│   └── tests/
│       └── __init__.py
├── requirements/
│   ├── base.txt               # Core dependencies
│   ├── local.txt              # Local development
│   └── production.txt         # Production
├── requirements.txt           # Flat list for Render deployment
├── Procfile                   # Render startup command
├── Dockerfile                 # Container definition
├── docker-compose.yml         # Local Docker setup
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── README.md                  # Project overview
├── RENDER_DEPLOYMENT.md       # Deployment guide
└── DEVELOPMENT.md             # This file
```

## Core Concepts

### 1. Message Forwarding System

**Problem**: Admin needs to receive user messages, but wants to reply directly without complex commands.

**Solution**: Reply-by-reply mapping with in-memory state tracking.

**How it works**:

```
User: /send_text Hello admin
  ↓
Bot forwards to admin: "Message from User (ID: 123456): Hello admin"
  ↓
Stores in forwarded_map: {admin_message_id: user_id}
  ↓
Admin replies to the forwarded message
  ↓
Bot detects admin reply and forwards to original user
```

**Code Location**: `src/handlers/echo.py`
- Function: `cmd_send_text()` - Creates forwarding and stores mapping
- Function: `admin_reply_to_forward()` - Detects and forwards admin replies

### 2. Multi-Language System

**Design**: JSON-based translations for easy maintenance and additions.

**Supported Languages**:
- English (`en`)
- Russian (`ru`)
- Uzbek (`uz`)

**How to add a language**:

1. Create `src/locales/xx.json` (where `xx` is language code):

```json
{
  "help_text": "Available commands:",
  "send_text_help": "Send message to admin"
}
```

2. Update language keyboard in `src/handlers/echo.py`:

```python
# In cmd_start()
language_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="English 🇬🇧", callback_data="lang_en"),
            InlineKeyboardButton(text="Русский 🇷🇺", callback_data="lang_ru"),
            InlineKeyboardButton(text="Uzbek 🇺🇿", callback_data="lang_uz"),
            # Add here: InlineKeyboardButton(text="Name 🏳️", callback_data="lang_xx"),
        ]
    ]
)
```

### 3. FSM States (Minimal Usage)

Currently only used for language selection. States defined in `src/states/states.py`:

```python
class PresentationCreation(StatesGroup):
    language = State()  # Stores user's selected language
```

To extend:

1. Add new state class
2. Register in handler with `@dp.message_handler(state=NewState.new_state)`
3. Use `state.set()` to transition

### 4. Configuration System

**Loading from `.env`**:

```python
from config.config import load_config

config = load_config()
# Access: config.tg_bot.token, config.admin_id
```

**Add new config values**:

1. Update `Config` dataclass in `config/config.py`
2. Add corresponding `.env` variable
3. Update `load_config()` function

## Adding New Commands

### Simple Command (No State)

```python
from aiogram import types
from aiogram.dispatcher import FSMContext

@dp.message_handler(commands=['newcmd'])
async def cmd_newcmd(message: types.Message):
    language = message.from_user.language_code or 'en'
    text = get_translation('key_name', language)
    await message.reply(text)
```

### Command with Keyboard

```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Option 1", callback_data="opt_1")]
    ]
)

await message.reply("Choose:", reply_markup=keyboard)
```

### Callback Handler

```python
@dp.callback_query_handler(lambda c: c.data.startswith('opt_'))
async def process_callback(query: types.CallbackQuery):
    option = query.data.split('_')[1]
    await query.answer(f"Selected: {option}")
```

## Testing Locally

### 1. Setup

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt

# Create .env with your token and admin ID
cp .env.example .env
```

### 2. Run Bot

```bash
python bot.py
```

### 3. Test Commands

- `/start` - Select language
- `/send_text hello` - Send message to admin
- Admin: Reply to forwarded message
- Admin: `/reply 123456 hello` - Manual reply

### 4. Debug Tips

- Check logs for errors: `python bot.py 2>&1 | grep -i error`
- Verify ADMIN_ID: Use `/send_text test` and check if you receive it
- Test forwarding: Reply to forwarded message as admin

## Using with Docker

### Local Development

```bash
docker-compose up
```

### Production Deployment

See `RENDER_DEPLOYMENT.md` for cloud deployment.

## Code Style

- Follow PEP 8
- Use type hints where possible
- Document complex functions with docstrings
- Keep handlers in `src/handlers/echo.py` (currently all in one file)

Example:

```python
async def process_text(
    message: types.Message,
    state: FSMContext
) -> None:
    """Process user text message and forward to admin.
    
    Args:
        message: User's message
        state: FSM context for state management
    """
    # Implementation
```

## Common Issues & Solutions

### Bot Token Conflict ("TerminatedByOtherGetUpdates")

**Problem**: Another polling instance using same token

**Solution**: 
```bash
pkill -f 'python bot.py'  # Kill other instances
```

Or get new bot token from @BotFather

### HTML Parse Mode Errors

**Problem**: Angle brackets in messages cause entity parsing errors

**Solution**: 
- Remove `<` and `>` from messages
- Or escape: `&lt;` and `&gt;`

### Admin not receiving messages

**Problem**: ADMIN_ID mismatch

**Solution**:
```bash
# Get your numeric ID
# Send to @userinfobot on Telegram
# Copy numeric ID and update .env
echo "ADMIN_ID=your_id" >> .env
```

### Message forwarding not working

**Problem**: In-memory forwarded_map cleared on restart

**Solution**:
- This is expected on local development (restart loses mapping)
- For production, implement persistent storage (database/file)

## Performance Considerations

**Current Limitations**:
- In-memory state lost on bot restart
- Blocking `aiogram.start_polling()` means no graceful shutdown
- No database for persistent mapping

**Scaling Tips**:
1. Add Redis for state persistence
2. Use webhooks instead of polling for lower latency
3. Implement database models in `src/models/models.py`
4. Add async database driver (motor/tortoise-orm)

## Deployment

### Local
```bash
python bot.py
```

### Docker
```bash
docker-compose up
```

### Render (Cloud)
See `RENDER_DEPLOYMENT.md` for step-by-step instructions.

## Contributing

1. Fork repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Make changes and test locally
4. Commit: `git commit -m "Add feature X"`
5. Push: `git push origin feature/my-feature`
6. Create Pull Request

## Resources

- [aiogram 2.15 Documentation](https://docs.aiogram.dev/en/latest/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Render Docs](https://render.com/docs)
- [@BotFather](https://t.me/botfather) - Create/manage bots
- [@userinfobot](https://t.me/userinfobot) - Get your numeric ID

## License

MIT License - See LICENSE file or README.md

---

**Last Updated**: 2024  
**Maintained By**: Project Team  
**Python Version**: 3.14+ (with pre-built wheels)  
**Framework**: aiogram 2.15
