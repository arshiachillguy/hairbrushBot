from bot_channels import CHANNELS
from services import get_last_posts
from telethon import TelegramClient, events

# from telethon.client import buttons
from telethon.tl.custom import Button


## just reply on /start command
def register_handlers(client: TelegramClient):
    @client.on(events.NewMessage(pattern="/start"))
    async def start_handler(event):
        await event.reply("hello buddy.")


## show topics we have
def topics_handlers(bot_client: TelegramClient, user_client: TelegramClient):

    # @bot_client.on(events.NewMessage(pattern="/topics"))
    # async def all_topics_handlers(event):
    #     await event.reply(
    #         "select one topic : ",
    #         buttons=[
    #             [Button.inline("جنگ", data="t_war")],
    #             [Button.inline("بیتکوین", data="t_BTC")],
    #             [Button.inline("تکنولوژی", data="t_tech")],
    #             [Button.inline("هوش مصنوعی", data="t_ai")],
    #             [Button.inline("فوتبال", data="t_football")],
    #             [Button.inline("فرمول1", data="t_f1")],
    #         ],
    #     )
    #
    #

    # Main categories
    @bot_client.on(events.NewMessage(pattern="/topics"))
    async def topics_handler(event):
        await event.respond(
            "Select a category:",
            buttons=[
                [Button.inline("اتفاقات و حوادث", data="category_events")],
                [Button.inline("اقتصاد", data="category_economy")],
                [Button.inline("تکنولوژی", data="category_technology")],
                [Button.inline("ورزش", data="category_sports")],
            ],
        )

    # event
    @bot_client.on(events.CallbackQuery(pattern=b"category_events"))
    async def events_category_handler(event):
        await event.edit(
            "Select a topic:",
            buttons=[
                [Button.inline("جنگ", data="events:war")],
                [Button.inline("🔙بازگشت", data="back_to_categories")],
            ],
        )

    # economic
    @bot_client.on(events.CallbackQuery(pattern=b"category_economy"))
    async def economy_category_handler(event):
        await event.edit(
            "Select a topic:",
            buttons=[
                [Button.inline("ارز دیجیتال", data="economy:crypto")],
                [Button.inline("بورس", data="economy:stock")],
                [Button.inline("فارکس", data="economy:forex")],
                [Button.inline("🔙بازگشت", data="back_to_categories")],
            ],
        )

    # sports
    @bot_client.on(events.CallbackQuery(pattern=b"category_sports"))
    async def sports_category_handler(event):
        await event.edit(
            "Select a topic:",
            buttons=[
                [Button.inline("فوتبال", data="sports:football")],
                [Button.inline("فرمول یک", data="sports:f1")],
                [Button.inline("UFC", data="sports:ufc")],
                [Button.inline("بسکتبال", data="sports:basketball")],
                [Button.inline("🔙بازگشت", data="back_to_categories")],
            ],
        )

    # technology
    @bot_client.on(events.CallbackQuery(pattern=b"category_technology"))
    async def Tech_topic(event):
        await event.edit(
            "یکی از موضوعات زیر را انتخاب کنید : ",
            buttons=[
                [Button.inline("هوش مصنوعی ", data="technology:ai")],
                [Button.inline("سخت افزار کامپیوتر ", data="technology:hardware")],
                [Button.inline("برنامه نویسی", data="technology:programming")],
                [Button.inline("🔙 بازگشت", data="back_topics")],
            ],
        )

    # back to the main category
    @bot_client.on(events.CallbackQuery(pattern=b"back_to_categories"))
    async def back_to_categories_handler(event):
        await event.edit(
            "Select a category:",
            buttons=[
                [Button.inline("اتفاقات و حوادث", data="category_events")],
                [Button.inline("اقتصاد", data="category_economy")],
                [Button.inline("تکنولوژی", data="category_technology")],
                [Button.inline("ورزش", data="category_sports")],
            ],
        )

        # # whenever recieved query data started with pattern like that, callback will happen
        # @bot_client.on(events.CallbackQuery(pattern=b"t_"))
        # async def topic_callback(event):
        #     await event.answer()

        #     # converts byte to str
        #     topic_id = event.data.decode("utf-8")

        #     channel = CHANNELS[topic_id]["source"]

        #     posts = await get_last_posts(user_client, channel, 10)

        #     # every new post in a new message
        #     for post in posts:
        #         await event.respond(post)

    @bot_client.on(events.CallbackQuery(pattern=b"(events|economy|technology|sports):"))
    async def topic_callback(event):
        await event.answer()

        data = event.data.decode("utf-8")

        # it will separate topic from category
        category_id, topic_id = data.split(":")

        # put them next to eachother in topic
        topic = CHANNELS[category_id]["topics"][topic_id]

        # bring the source of topic we want in above lines
        sources = topic["sources"]

        with open("forbidden_words.txt", "r", encoding="utf-8") as f:
            forbidden_words = []
            for line in f:
                clean_line = line.strip()
                forbidden_words.append(clean_line)
                print(repr(forbidden_words))

        # show every posts of every channels in one message
        for source in sources:
            print("source :", source)
            posts = await get_last_posts(user_client, source, 10)
            print(f"posts i got from {source} : ", len(posts))

            for post in posts:

                is_bad = False
                
                for word in forbidden_words:
                    if word in post:
                        print(repr(word))
                        is_bad = True
                        break

                if is_bad == True:
                    continue
                else:
                    await event.respond(post)
    
            
