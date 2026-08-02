from telethon import TelegramClient



async def get_last_posts(
        user_client: TelegramClient,
        channel,
        limit=2
):

    posts = []

    async for message in user_client.iter_messages(
        channel,
        limit=limit
    ):

        if message.text:
            posts.append(message.text)


    return posts