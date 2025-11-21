# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-11-21

### Major Features

#### Admin Contact System
- Users can send messages to admin via `/send_text` command
- Admin receives messages with full user context (name, ID, profile)
- Multi-language user interface (English, Russian, Uzbek)

#### Smart Reply Mapping
- Admin can reply directly to forwarded messages
- Bot automatically forwards admin replies to original users
- Support for multiple content types:
  - Text messages
  - Photos
  - Documents
  - Stickers

#### Multi-Language Support
- 3 languages built-in: English, Russian, Uzbek
- JSON-based locale system for easy maintenance
- Easy to add new languages
- User language selection on `/start` command

#### Admin Commands
- `/reply user_id message` - Fallback manual reply command
- Admin-only message forwarding
- ADMIN_ID configuration via environment variable

### Technical Details

#### Python & Aiogram
- Python 3.14+ with pre-built wheel installation strategy
- aiogram 2.15 (downgradled from 3.x for Python 3.14 compatibility)
- Long-polling message handling
- HTML parse mode for rich text formatting

#### Configuration
- Environment-based configuration via `.env` file
- BOT_TOKEN - Telegram bot API token
- ADMIN_ID - Numeric ID of admin user
- OPENAI_API_KEY - Kept for future extensibility (currently unused)

#### Deployment
- Render-ready with `Procfile` and `requirements.txt`
- Docker support via `Dockerfile` and `docker-compose.yml`
- CI/CD workflow with GitHub Actions for syntax checking

### Documentation

Created comprehensive documentation:
- **README.md** - Project overview and quick start
- **RENDER_DEPLOYMENT.md** - Step-by-step cloud deployment guide
- **DEVELOPMENT.md** - Developer guide with examples
- **.env.example** - Configuration template
- **.github/workflows/python-check.yml** - Automated syntax validation

### Architecture

**Handlers** (`src/handlers/echo.py`):
- `cmd_start()` - Language selection
- `cmd_help()` - Command help
- `cmd_send_text()` - Forward message to admin
- `admin_reply_to_forward()` - Auto-forward admin replies
- `admin_reply()` - Manual reply command
- Greeting handlers (`/hello`, `/hi`)
- Fallback greeting for non-commands

**State Management**:
- FSMContext for language selection
- Global `forwarded_map: dict[int, int]` for reply tracking

**Localization** (`src/locales/`):
- JSON-based translations
- Language-aware command descriptions
- User confirmations in selected language

### Breaking Changes from Previous Version

- ❌ Removed OpenAI integration (GPT-based PPTX generation)
- ❌ Removed `/new` command (FSM-based presentation creation)
- ❌ Removed PPTX generation from bot logic
- ✅ **New**: Admin-controlled manual workflow for message handling

### Known Limitations

1. **In-Memory State**: Forwarded message mapping lost on bot restart
   - Solution: Use persistent storage (Redis/DB) for production

2. **Free Render Tier**: 15-minute inactivity spin-down
   - Impact: ~30 second delay to restart after inactivity
   - Solution: Upgrade to paid tier ($7/month) for true 24/7

3. **Single Admin**: Only one ADMIN_ID supported
   - Workaround: Share numeric ID across team; use message forwarding to group

### Verified Compatibility

- ✅ Python 3.14 with pre-built wheels
- ✅ macOS (development machine)
- ✅ Linux/Ubuntu (Render deployment)
- ✅ Docker containerization
- ✅ Multi-language text handling (UTF-8)

### Future Roadmap

Potential enhancements for future versions:

- [ ] Database integration for persistent message mapping
- [ ] Multiple admin support with admin groups
- [ ] Message history and logging
- [ ] Analytics and statistics
- [ ] Webhook support instead of polling
- [ ] More language support
- [ ] Message scheduling
- [ ] Attachment handling (file upload/download)
- [ ] Rate limiting and spam protection

---

## Development History

### Phase 1: Setup & Dependency Resolution
- Fixed Python 3.14 aiogram installation issues
- Resolved pydantic-core compilation failures
- Configured project virtual environment
- Set up VS Code Python interpreter path

### Phase 2: Feature Redesign
- Removed AI/OpenAI functionality
- Migrated from `/new` command to `/send_text` command
- Implemented admin contact system
- Added language-aware command help

### Phase 3: Admin Communication
- Implemented reply-by-reply message forwarding
- Created in-memory forwarded message mapping
- Added Uzbek confirmation message with emoji
- Supported multiple content types in replies

### Phase 4: Documentation & Deployment
- Created comprehensive README
- Wrote Render deployment guide
- Developed developer documentation
- Added GitHub Actions CI/CD workflow
- Created `.env.example` template

---

## Version History

| Version | Date | Status |
|---------|------|--------|
| 1.0.0 | 2024-11-21 | ✅ Current Release |

## Getting Help

- See [DEVELOPMENT.md](DEVELOPMENT.md) for development guide
- Check [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) for deployment issues
- Review [README.md](README.md) for feature overview
- Troubleshooting section in README for common issues

## License

MIT License - See LICENSE file or README.md for details
