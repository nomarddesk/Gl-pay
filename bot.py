import os
import logging
from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import (
    ChatJoinRequest,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Railway Environment Variables
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

# NovaPay Links
REGISTER_URL = os.getenv("REGISTER_URL", "https://your-register-link.com")
SUPPORT_URL = "https://t.me/novapacsr"

app = Client(
    "NovaPayBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    parse_mode=ParseMode.DISABLED  # Prevents HTML parse errors
)

WELCOME_TEXT = (
    "Welcome to Nova Pay!\n\n"
    "We offer fast transaction services with a USDT exchange rate of 112. "
    "Up to 4% (based on Indian Rupee) is possible.\n\n"
    "✅ You have been approved to join the channel.\n\n"
    "Click the button below to register on our platform:"
)

START_TEXT = (
    "Welcome to Nova Pay!\n\n"
    "We offer fast transaction services with a USDT exchange rate of 112. "
    "Up to 4% (based on Indian Rupee) is possible.\n\n"
    "Click the button below to register on our platform:"
)


def get_keyboard():
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📝 Register Now", url=REGISTER_URL)],
            [InlineKeyboardButton("💬 Contact Customer Care", url=SUPPORT_URL)]
        ]
    )


# 1. Approve immediately on join request, then DM the register link
@app.on_chat_join_request()
async def handle_join_request(client: Client, request: ChatJoinRequest):
    user = request.from_user
    logger.info(f"Join request from {user.id} (@{user.username})")

    # A. Approve immediately
    try:
        await client.approve_chat_join_request(
            chat_id=CHANNEL_ID,
            user_id=user.id
        )
        logger.info(f"Approved join request for user {user.id}")
    except Exception as e:
        err = str(e).upper()
        if "USER_ALREADY_PARTICIPANT" in err:
            logger.info(f"User {user.id} is already a participant")
        else:
            logger.error(f"Failed to approve {user.id}: {e}")

    # B. Send registration link + support button
    try:
        text = (
            f"Welcome to Nova Pay, {user.first_name}!\n\n"
            "We offer fast transaction services with a USDT exchange rate of 112. "
            "Up to 4% (based on Indian Rupee) is possible.\n\n"
            "✅ You have been approved to join the channel.\n\n"
            "Click the button below to register on our platform:"
        )
        await client.send_message(
            chat_id=user.id,
            text=text,
            reply_markup=get_keyboard(),
            disable_web_page_preview=True
        )
        logger.info(f"Sent welcome/register message to {user.id}")
    except Exception as e:
        logger.error(f"Could not DM user {user.id}: {e}")


# 2. Handle /start if a user opens the bot directly
@app.on_message(filters.command("start") & filters.private)
async def handle_start(client: Client, message):
    await message.reply_text(
        text=START_TEXT,
        reply_markup=get_keyboard(),
        disable_web_page_preview=True
    )


if __name__ == "__main__":
    app.run()
