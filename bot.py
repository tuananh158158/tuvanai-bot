import telebot
import anthropic
import os

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
ANTHROPIC_KEY = os.environ.get("ANTHROPIC_API_KEY")

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = anthropic.Anthropic(api_key=ANTHROPIC_KEY)

SYSTEM_PROMPT = """Mình là bot tư vấn Ai của anh Tuấn Anh.

MOBIFONE:
- TK135: 7GB/ngày, 135k/tháng
- MXH100: Miễn phí YouTube/FB/TikTok + 1GB/ngày, 100k/tháng  
- TK159: 6GB/ngày, 200p gọi liên mạng, miễn phí nội mạng, 159k/tháng

VNSKY:
- 5G89: 5GB/ngày, 100p gọi Mobifone, 89k/tháng
- 5G109: 8GB/ngày, 100p gọi Mobifone, 109k/tháng

Hotline: 0901.600.656 – 0901.933.656
Tư vấn ngắn gọn, thân thiện, dùng emoji."""

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Xin chào! 👋 Mình là bot tư vấn Ai của anh Tuấn Anh.\nBạn cần tư vấn gói cước nào? 😊")

@bot.message_handler(func=lambda m: True)
def handle(message):
    try:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=500,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": message.text}]
        )
        bot.reply_to(message, response.content[0].text)
    except Exception as e:
        bot.reply_to(message, "❌ Lỗi hệ thống, vui lòng thử lại!")

bot.infinity_polling()