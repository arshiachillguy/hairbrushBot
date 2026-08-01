from telethon import TelegramClient, events
from telethon.tl.custom import Button


## just reply on /start command
def register_handlers(client: TelegramClient):
    @client.on(events.NewMessage(pattern="/start"))
    async def start_handler(event):
        await event.reply("hello buddy.")


## show topics we have
def topics_handlers(client: TelegramClient):
    @client.on(events.NewMessage(pattern="/topics"))
    async def all_topics_handlers(event):
        await event.reply(
            "select one topic : ",
            buttons=[
                [Button.inline("جنگ", data="topic_war")],
                [Button.inline("بیتکوین", data="topic_BTC")],
            ],
        )

    @client.on(events.CallbackQuery(data=b"topic_war"))
    async def war_callback(event):
        await event.answer()
        await event.respond("اخبار رو میزاریم  اینجا  فعلا خالیه پس نگرانی نداریم ماچ ")
