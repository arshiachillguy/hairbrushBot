from google import genai

def create_gemini_client(api_key: str):
    return genai.Client(api_key=api_key)

def summarize_text(client, text: str) -> str:
    if not text or not text.strip():
        return "No valid post found to summarise."

    prompt = f"""این چند خبر را پردازش کن.
            برای هر خبر:
            - عنوان بده
            - خلاصه کن (حداکثر ۲-۳ جمله)

            اخبار: {text} """

    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
        )
        return interaction.output_text
    except Exception as e:
        print(f"[Gemini Error] {e}")
        return "Geneni Connection Error. Try Again Later!"