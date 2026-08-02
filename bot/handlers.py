from telethon import TelegramClient, events
from telethon.tl.custom import Button

from channels import CHANNELS
from services import get_last_posts

## just reply on /start command
def register_handlers(client: TelegramClient):
    @client.on(events.NewMessage(pattern="/start"))
    async def start_handler(event):
        await event.reply("hello buddy.")


## show topics we have
def topics_handlers(bot_client: TelegramClient,user_client: TelegramClient):
    
    @bot_client.on(events.NewMessage(pattern="/topics"))
    async def all_topics_handlers(event):
        await event.reply(
            "select one topic : ",
            buttons=[
                [Button.inline("جنگ", data="t_war")],
                [Button.inline("بیتکوین", data="t_BTC")],
                [Button.inline("تکنولوژی", data="t_tech")],
                [Button.inline("هوش مصنوعی", data="t_ai")],
                [Button.inline("فوتبال", data="t_football")],
                [Button.inline("فرمول1", data="t_f1")]
            ],
        )

    # whenever recieved query data started with pattern like that, callback will happen
    @bot_client.on(events.CallbackQuery(pattern=b"t_"))
    async def topic_callback(event):
        await event.answer()

        # converts byte to str
        topic_id = event.data.decode("utf-8")
        
        channel = CHANNELS[topic_id]["source"]

        posts = await get_last_posts(user_client, channel, 10)

        #every new post in a new message
        for post in posts:
            await event.respond(post)