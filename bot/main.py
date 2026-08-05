import logging
import os

from dotenv import load_dotenv
from gemini_service import create_gemini_client
from handlers import register_handlers, topics_handlers
from telethon import TelegramClient

logging.basicConfig(
    format="[%(levelname)s %(asctime)s] %(name)s: %(message)s", level=logging.INFO
)

load_dotenv()

## read form .env file
api_id_str = os.getenv("API_ID")
api_hash = os.getenv("API_HASH")
bot_token = os.getenv("BOT_TOKEN")
my_chat_id_str = os.getenv("MY_CHAT_ID")
gemini_api_key = os.getenv("GEMINI_API_KEY")

## check we have .env file or not
if api_id_str is None:
    raise ValueError("api_id_str isn in .env file.")
if api_hash is None:
    raise ValueError("api_hash isn in .env file")
if bot_token is None:
    raise ValueError("bot_token isn in .env file.")
if my_chat_id_str is None:
    raise ValueError("my_chat_id isn't in .env file.")
if gemini_api_key is None:
    raise ValueError("gemini_api_key isn't in .env file.")

api_id = int(api_id_str)

my_chat_id = int(my_chat_id_str)

bot_client = TelegramClient("bot", api_id, api_hash)

user_client = TelegramClient("user_session", api_id, api_hash)

# GEMINIIIII CLaIEnTTT !!!!!!!
gemini_client = create_gemini_client(gemini_api_key)

# Bot_client uses bot token,
# while user_client uses a personal Telegram session
bot_client.start(bot_token=bot_token)
user_client.start()


register_handlers(bot_client)
topics_handlers(bot_client, user_client, gemini_client)


async def send_startup_message():
    await bot_client.send_message(my_chat_id, "bot started click on /topics to see what topic we created for you. ")


bot_client.loop.run_until_complete(send_startup_message())
bot_client.run_until_disconnected()
