from google import genai


def create_gemini_client(api_key: str):
    return genai.Client(api_key=api_key)

# edit promt and change it to better one . 
def summarize_text(client, text: str) -> str:
    if not text or not text.strip():
        return "No valid post found to summarise."

    prompt = f"""شما یک دستیار خلاصه‌ساز اخبار هستید. وظیفه شما پردازش خبرهای زیر و تبدیل آن‌ها به یک پیام تلگرامی مرتب است.
    
    قوانین:
    1. فقط خبرهای واقعی و مرتبط را پردازش کن. پیام‌های تبلیغاتی، تکراری یا بی‌ربط را کاملاً حذف کن.
    2. خبرهای هر کانال را زیر یک عنوان جدا از هم قرار بده.
    3. برای هر خبر داخل یک کانال:
       - یک عنوان کوتاه بنویس
       - خلاصه‌ای حداکثر ۲ تا ۳ جمله بنویس
       مهم: برای پررنگ کردن کلمات فقط و فقط از تگ HTML به این شکل استفاده کن: <b>کلمه</b>
       هرگز از ** یا __ یا هیچ نماد مارک‌داون دیگری استفاده نکن.
       - هیچ اطلاعاتی که در متن اصلی نیست اضافه نکن
    4. کلمات کلیدی مهم (اسم شرکت‌ها، ابزارها، اعداد مهم) را با <b>...</b> بولد کن.
    5. آیدی کانال را فقط یک‌بار در پایین خبرهای همان کانال بنویس، نه برای هر خبر جداگانه.
    6. خروجی باید دقیقاً از این قالب پیروی کند:
    
    خلاصه‌ای از اخبار زیر، بدون هیچ تغییر یا اضافه‌ای:
    
    ━━━━━━━━━━
    
    ۱. <b>{{عنوان خبر اول}}</b>
    {{خلاصه خبر اول}}
    
    ۲. <b>{{عنوان خبر دوم}}</b>
    {{خلاصه خبر دوم}}
    
    🆔 {{آیدی کانال}}
    ━━━━━━━━━━
    
    اگر چند کانال وجود دارد، همین قالب را برای هر کانال جدا تکرار کن.
    
    اخبار برای پردازش:
    {text}
    """
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        print(f"[Gemini Error] {e}")
        return "Geneni Connection Error. Try Again Later!"
