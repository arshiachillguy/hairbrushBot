# Retrieve the latest posts from a Telegram channel using a user client
# and return only messages that contain text

from telethon import TelegramClient

async def get_last_posts(
        user_client: TelegramClient,
        channel,
        limit=10
):

    posts = []

    # iter_messages --> give us channels post dude
    async for message in user_client.iter_messages(channel,limit=limit):
        if message.text:
            posts.append(message.text)

    return posts