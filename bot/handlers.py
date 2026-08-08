from pathlib import Path

from bot_channels import CHANNELS
from gemini_service import summarize_text
from services import contains_forbidden_words, get_last_posts
from telethon import TelegramClient, events
from telethon.tl.custom import Button

# to find forbidden_words.txt
BASE_DIR = Path(__file__).resolve().parent


## just reply on /start command
def register_handlers(client: TelegramClient):
    @client.on(events.NewMessage(pattern="/start"))
    async def start_handler(event):
        await event.respond(
            "به ربات خوش اومدی",
            buttons=[
                [
                    Button.text("📰 موضوعات"),
                    Button.text("ℹ️ github link"),
                ]
            ],
        )


# remembers which posts we already summarized for each source
already_sent = {}


## show topics we have
def topics_handlers(
    bot_client: TelegramClient, user_client: TelegramClient, gemini_client
):

    # Now it reads this file once for all
    with open(BASE_DIR / "forbidden_words.txt", "r", encoding="utf-8") as f:
        forbidden_words = []
        for line in f:
            clean_line = line.strip()
            forbidden_words.append(clean_line)
            # print(repr(forbidden_words))

     #about
    @bot_client.on(events.NewMessage(pattern="ℹ️ github link"))
    async def about_handler(event):
         await event.respond("لینک گیت هاب : https://github.com/arshiachillguy/NewsBot")

    # Main categories
    @bot_client.on(events.NewMessage(pattern="📰 موضوعات"))
    @bot_client.on(events.NewMessage(pattern="/topics"))
    async def topics_handler(event):
        await event.respond(
            "یک دسته را انتخاب کنید:",
            buttons=[
                [Button.inline("اتفاقات و حوادث", data="category_events")],
                [Button.inline("اقتصاد", data="category_economy")],
                [Button.inline("تکنولوژی", data="category_technology")],
                [Button.inline("ورزش", data="category_sports")],
                [Button.inline("سلامت و سبک زندگی",data="category_health")]
            ],
        )

    # event
    @bot_client.on(events.CallbackQuery(pattern=b"category_events"))
    async def events_category_handler(event):
        await event.edit(
            "موضوع را انتخاب کنید:",
            buttons=[
                [Button.inline("جنگ", data="events:war")],
                [Button.inline("🔙بازگشت", data="back_to_categories")],
            ],
        )

    # economic
    @bot_client.on(events.CallbackQuery(pattern=b"category_economy"))
    async def economy_category_handler(event):
        await event.edit(
            "یک دسته را انتخاب کنید:",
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
            "موضوع را انتخاب کنید:",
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
            "موضوع را انتخاب کنید:",
            buttons=[
                [Button.inline("هوش مصنوعی ", data="technology:ai")],
                [Button.inline("برنامه نویسی", data="technology:programming")],
                [Button.inline("🔙 بازگشت", data="back_to_categories")],
            ],
        )

    # health
    @bot_client.on(events.CallbackQuery(pattern=b"category_health"))
    async def heath_topic(event):
        await event.edit(
            "موضوع را انتخاب کنید : ",
            buttons=[
                [Button.inline("ورزش و سلامت بدن",data="health:wellness")],
                [Button.inline("🔙 بازگشت", data="back_to_categories")]
            ]
        )
        

    # back to the main category
    @bot_client.on(events.CallbackQuery(pattern=b"back_to_categories"))
    async def back_to_categories_handler(event):
        await event.edit(
            "یک دسته را انتخاب کنید:",
            buttons=[
                [Button.inline("اتفاقات و حوادث", data="category_events")],
                [Button.inline("اقتصاد", data="category_economy")],
                [Button.inline("تکنولوژی", data="category_technology")],
                [Button.inline("ورزش", data="category_sports")],
                [Button.inline("سلامت و سبک زندگی",data="category_health")]
            ],
        )

    @bot_client.on(events.CallbackQuery(pattern=b"(events|economy|technology|sports|health):"))
    async def topic_callback(event):
        await event.answer()

        wait_message = await event.respond("⏳ تا تخمه هارو بیاری اخبار آمادس...")

        try:
            data = event.data.decode("utf-8")

            # it will separate topic from category
            category_id, topic_id = data.split(":")

            # put them next to eachother in topic
            topic = CHANNELS[category_id]["topics"][topic_id]

            # bring the source of topic we want in above lines
            sources = topic["sources"]

            # We don't send channels output directly anymore so it goes this way
            # Reminder: I haven't delete forbidden words dude. it's in the services.py! haha
            all_posts = []
            post_by_source = {}

            for source in sources:
                print(f"Receiving POsts from source :{source}")

                posts = await get_last_posts(user_client, source, 10)

                clean_posts = [
                    post
                    for post in posts
                    if not contains_forbidden_words(post, forbidden_words)
                ]
                # only keeps posts we haven't sent before
                if source not in already_sent:
                    already_sent[source] = set()

                new_posts = [
                    post for post in clean_posts if post not in already_sent[source]
                ]

                if new_posts:
                    all_posts.extend(new_posts)
                    post_by_source[source] = new_posts
            # check already_sent list to make sure still we don't receive fresh news
            if not all_posts:
                await wait_message.edit(
                    f"خبر جدیدی از {topic['name']} منتشر نشده، هنوز باید صبر کنیم ..."
                )
                return

            combined_text = "\n\n\n\n".join(all_posts)

            summary = summarize_text(gemini_client, combined_text)

            # Replace the 'Please wait' message with the summary result
            await wait_message.edit(summary, parse_mode="html")

            # only now after successful edit , mark posts as sent
            for source, posts in post_by_source.items():
                for post in posts:
                    already_sent[source].add(post)

        except Exception as e:
            print(f"[ERROR] {type(e).__name__}: {e}")
            await wait_message.edit("یبار دیگه تلاش کن خوشگله💋")
            # ok honey i will try again .
