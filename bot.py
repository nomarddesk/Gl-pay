import os
import logging
from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import ChatJoinRequest, InlineKeyboardMarkup, InlineKeyboardButton

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

# GL Pay links
REGISTER_URL = "https://glpay.net/invite/JEKKD"
SUPPORT_URL = "https://t.me/jessyglpay"
BRAND_NAME = "GL Pay"

WELCOME_TEXT = (
    "Welcome to GL Pay!\n\n"
    "✔️GL Pay offers a faster sales service, and users can earn a reward of 3.2% + 6 rupees for every order they place. ⚡️⚡️\n\n"
    "🎖️🎖️Registation link 📎📎\n\n"
    "https://glpay.net/invite/JEKKD\n"
    "https://glpay.net/invite/JEKKD\n"
    "https://glpay.net/invite/JEKKD\n"
    "https://glpay.net/invite/JEKKD\n\n"
    "🎖️🎖️After registering, please place an order and connect to UPI for faster sales. We will send you more orders every hour. Thank you for your cooperation. ✅✅\n\n"
    "✉️✉️https://t.me/jessyglpay\n\n"
    "✅ You have been approved to join the channel.\n\n"
    "Click the button below to register on our platform:"
)

app = Client(
    "GLPayBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    parse_mode=ParseMode.DISABLED
)

def get_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📝 Register Now", url=REGISTER_URL)],
        [InlineKeyboardButton("💬 Contact Customer Care", url=SUPPORT_URL)]
    ])

@app.on_chat_join_request()
async def handle_join_request(client: Client, request: ChatJoinRequest):
    user = request.from_user
    logger.info(f"Join request from {user.id} (@{user.username})")

    try:
        await client.approve_chat_join_request(chat_id=CHANNEL_ID, user_id=user.id)
        logger.info(f"Approved join request for user {user.id}")
    except Exception as e:
        err = str(e).upper()
        if "USER_ALREADY_PARTICIPANT" in err or "HIDE_REQUESTER_MISSING" in err:
            logger.info(f"User {user.id} already approved or request missing")
        else:
            logger.error(f"Failed to approve {user.id}: {e}")

    try:
        await client.send_message(
            chat_id=user.id,
            text=f"Welcome to {BRAND_NAME}, {user.first_name}!\n\n{WELCOME_TEXT}",
            reply_markup=get_keyboard(),
            disable_web_page_preview=True
        )
        logger.info(f"Sent welcome/register message to {user.id}")
    except Exception as e:
        logger.error(f"Could not DM user {user.id}: {e}")

@app.on_message(filters.command("start") & filters.private)
async def handle_start(client: Client, message):
    await message.reply_text(
        text=WELCOME_TEXT,
        reply_markup=get_keyboard(),
        disable_web_page_preview=True
    )

if __name__ == "__main__":
    app.run()
