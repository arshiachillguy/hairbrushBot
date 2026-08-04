# Retrieve the latest posts from a Telegram channel using a user client
# and return only messages that contain text

from telethon import TelegramClient


async def get_last_posts(user_client: TelegramClient, channel, limit):

    posts = []

    async for message in user_client.iter_messages(channel,limit=limit):

        if message.text:
            posts.append(message.text)
            
    # Clean doucoments and return them as a single string, separated by newlines
    return posts

# Tadaaa!! That's how I promised.
def contains_forbidden_words(text, forbidden_words):
    for word in forbidden_words:
        if word in text:
            return True
    return False