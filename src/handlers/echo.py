import logging
from aiogram import types, Dispatcher
from aiogram.dispatcher import FSMContext
from aiogram.utils.callback_data import CallbackData
from src.keyboards.keyboards import language_selection_keyboard
from src.utils.language import set_language, get_translation, get_language
from config import load_config
import os


logging.basicConfig(level=logging.INFO)

# Map admin_message_id -> user_id for reply-by-reply mapping
forwarded_map: dict[int, int] = {}

async def cmd_start(message: types.Message, state: FSMContext):
    await message.reply(
        get_translation("start"),
        reply_markup=language_selection_keyboard()
    )

async def handle_language_selection(callback: types.CallbackQuery, state: FSMContext):
    lang_mapping = {"lang_uz": "uz", "lang_ru": "ru", "lang_en": "en"}
    selected_language = lang_mapping.get(callback.data)
    if not selected_language:
        return await callback.answer("Invalid selection")

    await set_language(state, selected_language)
    await callback.message.edit_text(get_translation("start", selected_language))

# /help command
async def cmd_help(message: types.Message, state: FSMContext = None):
    language = None
    try:
        if state is not None:
            language = await get_language(state)
    except Exception:
        language = None

    # Use translations (fallback to default inside get_translation)
    await message.reply(get_translation("help", language))


# Greeting commands
async def cmd_hello(message: types.Message):
    # Simple friendly greeting; keep it local and avoid calling AI here
    await message.reply("Hello! I can create presentations. Use /new to start or /help to see commands.")

async def cmd_hi(message: types.Message):
    await cmd_hello(message)


# /send_text command will forward user's message to admin (no AI generation)


def register_handlers(dp: Dispatcher):
    """Register all handlers for the dispatcher"""
    dp.register_message_handler(cmd_start, commands="start")
    dp.register_message_handler(cmd_help, commands="help")
    dp.register_message_handler(cmd_hello, commands=["hello", "hi"])
    dp.register_callback_query_handler(handle_language_selection)
    # removed /new flow handlers (manual admin handling via /send_text)

    # Admin reply command: /reply <user_id> <text>
    async def admin_reply(message: types.Message):
        cfg = load_config()
        admin_id = cfg.admin_id
        # Only the configured admin may use this command
        if admin_id is None or message.from_user.id != admin_id:
            return await message.reply("Sizda ushbu buyruqni ishlatish uchun ruxsat yo'q.")

        args = (message.text or "").split(maxsplit=2)
        if len(args) < 3:
            return await message.reply("Foydalanish: /reply user_id xabaringiz")
        try:
            target_id = int(args[1])
        except ValueError:
            return await message.reply("Noto'g'ri foydalanuvchi identifikatori.")

        text = args[2]
        try:
            await message.bot.send_message(target_id, text)
            await message.reply("Xabar foydalanuvchiga yuborildi.")
        except Exception as e:
            await message.reply(f"Xabar yuborishda xatolik yuz berdi: {e}")

    dp.register_message_handler(admin_reply, commands="reply")

    # /send_text <message> - forward user's message to admin
    async def cmd_send_text(message: types.Message, state: FSMContext = None):
        cfg = load_config()
        admin_id = cfg.admin_id
        text = (message.text or "").strip()
        # Remove the command part
        parts = text.split(maxsplit=1)
        if len(parts) < 2 or parts[1].strip() == "":
            return await message.reply("Foydalanish: /send_text xabaringiz\nMisol: /send_text Prezentatsiya yaratishda yordam kerak")

        user_msg = parts[1].strip()

        # Build the admin notification
        user = message.from_user
        user_info = (
            f"User: {user.full_name} (@{user.username if user.username else 'n/a'})\n"
            f"User ID: {user.id}\n"
            f"Language: {user.language_code if hasattr(user, 'language_code') else 'n/a'}\n"
        )

        admin_text = (
            f"{user.full_name}dan xabar keldi\n"
            f"{user_info}\n"
            f"Xabar:\n{user_msg}\n\n"
            f"Javob qaytarish: /reply {user.id} xabaringiz"
        )

        if admin_id is None:
            return await message.reply("Administrator sozlanmagan. Iltimos, bot egasi bilan bog'laning.")

        try:
            sent = await message.bot.send_message(admin_id, admin_text)
            # store mapping so admin can reply to this forwarded message
            try:
                forwarded_map[sent.message_id] = user.id
            except Exception:
                # ignore if mapping fails for any reason
                pass

            # Confirm to user in Uzbek and add a smiling emoji
            try:
                await message.reply("Xabaringiz Azamat ga jo'natildi, iltimos javobni kuting 😊")
            except Exception:
                # fallback to plain english message if reply fails
                await message.reply("Xabaringizni yuborishda muammo yuz berdi.")
        except Exception as e:
            await message.reply(f"Xabar yuborishdagi xatolik: {e}")

    dp.register_message_handler(cmd_send_text, commands="send_text")

    # Admin reply-by-reply: when admin replies to the forwarded admin message,
    # forward that reply to the original user automatically.
    async def admin_reply_to_forward(message: types.Message):
        cfg = load_config()
        admin_id = cfg.admin_id
        # Only admin can use this automatic reply-by-reply
        if admin_id is None or message.from_user.id != admin_id:
            return

        rt = message.reply_to_message
        if not rt:
            return

        orig_user_id = forwarded_map.get(rt.message_id)
        if not orig_user_id:
            # not a forwarded admin message we know about
            return

        try:
            # Handle common content types
            if message.text:
                await message.bot.send_message(orig_user_id, message.text)
            elif message.photo:
                # send the largest photo size
                photo = message.photo[-1]
                await message.bot.send_photo(orig_user_id, photo.file_id, caption=(message.caption or None))
            elif message.document:
                await message.bot.send_document(orig_user_id, message.document.file_id, caption=(message.caption or None))
            elif message.sticker:
                await message.bot.send_sticker(orig_user_id, message.sticker.file_id)
            else:
                # fallback: notify admin that this content type isn't supported for forwarding
                await message.reply("This content type is not supported for automatic forwarding.")
                return

            await message.reply("Reply forwarded to user.")
        except Exception as e:
            await message.reply(f"Failed to forward reply to user: {e}")

    # Register handler: run for any message where reply_to_message exists
    dp.register_message_handler(admin_reply_to_forward, lambda m: getattr(m, 'reply_to_message', None) is not None)

    # Fallback: if a user sends a plain-text message that is NOT a command and is not in a state,
    # reply with a friendly greeting instead of invoking any AI functionality.
    def not_command(message: types.Message):
        text = (message.text or "").strip()
        return text != "" and not text.startswith("/")

    async def fallback_greeting(message: types.Message):
        await message.reply("Hi! I only respond to commands. Try /help or /send_text to contact admin.")

    dp.register_message_handler(fallback_greeting, not_command, state=None)