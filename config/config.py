from dataclasses import dataclass
import os

from dotenv import load_dotenv

from .base import getenv


@dataclass
class TelegramBotConfig:
    token: str


@dataclass
class Config:
    tg_bot: TelegramBotConfig
    admin_id: int | None = None


def load_config() -> Config:
    # Parse a `.env` file and load the variables into environment variables
    load_dotenv()

    bot_token = getenv("BOT_TOKEN")

    # ADMIN_ID is optional; if provided, cast to int
    admin_env = os.getenv("ADMIN_ID")
    admin_id = int(admin_env) if admin_env is not None and admin_env != "" else None

    return Config(
        tg_bot=TelegramBotConfig(token=bot_token),
        admin_id=admin_id,
    )
