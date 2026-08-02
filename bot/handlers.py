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
                [Button.inline("تکنولوژی", data="t_technologie")],
                [Button.inline("هوش مصنوعی", data="t_ai")]
            ],
        )

    @bot_client.on(events.CallbackQuery(data=b"t_war"))
    async def war_callback(event):
        await event.answer()


        channel = CHANNELS["t_war"]["source"]


        posts = await get_last_posts(
            user_client,
            channel,
            10
        )


        text = "\n\n".join(posts)


        await event.respond(text)
        
    # async def war_callback(event):
    #    await event.answer()
    #    await event.respond("اخبار رو میزاریم  اینجا  فعلا خالیه پس نگرانی نداریم ماچ ")
