import os
import logging
from telethon import TelegramClient, events
from dotenv import load_dotenv
from utils import grammer_correction

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
)
logger = logging.getLogger(__name__)

load_dotenv()

try:
    API_ID = int(os.getenv("API_ID"))
    API_HASH = os.getenv("API_HASH")
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    TARGET_CHAT_ID = int(os.getenv("TARGET_CHAT_ID"))
except Exception as e:
    logger.error("Error loading environment variables: %s", e)
    raise

client = TelegramClient('bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    logger.info("Received /start command from user_id=%s", event.sender_id)
    await event.respond('Hello! I am Grammar Correction Bot.')

@client.on(events.NewMessage(chats=TARGET_CHAT_ID, incoming=True))
async def correct_grammar(event):
    if event.out:  # skip messages sent by the bot
        logger.debug("Skipping outgoing message from bot.")
        return

    original_text = str(event.message.message).strip()
    logger.info("Received message: %r from user_id=%s", original_text, event.sender_id)
    if not original_text or original_text == "/start":
        logger.debug("Empty or /start message received, skipping.")
        return

    try:
        corrected_text = grammer_correction(original_text)
    except Exception as e:
        logger.exception("Error during grammar correction: %s", e)
        return

    if corrected_text == original_text or not corrected_text:
        logger.info("No correction needed for message: %r", original_text)
        return

    try:
        await client.send_message(
            event.chat_id,
            corrected_text,
            reply_to=event.message.id
        )
        logger.info("Sent corrected message: %r", corrected_text)
    except Exception as e:
        logger.exception("Failed to send corrected message: %s", e)


if __name__ == "__main__":
    logger.info("Bot is running...")
    print("Bot is running...")
client.run_until_disconnected()