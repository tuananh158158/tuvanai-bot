import telebot
import google.generativeai as genai
import os

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="""Bạn là tư vấn viên sim của Đại lý Sim Khánh Hoà.
Trả lời ngắn gọn, thân thiện, dùng emoji phù hợp.

THÔNG TIN GÓI CƯỚC:

📱 MOBIFONE:
- Gói TK135: 7GB/ngày, gia hạn 135.000đ/tháng
- Gói MXH100: Miễn phí YouTube + Facebook + TikTok, 1GB/ngày, gia hạn 100.000đ/tháng
- Gói TK159: 6GB/ngày, 200 phút gọi liên mạng, miễn phí gọi nội mạng Mobifone, gia hạn 159.000đ/tháng

🌐 VNSKY:
- Gói 5G89: 5GB/ngày, 100 phút gọi Mobifone, gia hạn 89.000đ/tháng
- Gói 5G109: 8GB/ngày, 100 phút gọi Mobifone, gia hạn 109.000đ/tháng

📞 Hotline tư vấn: 0901.600.656 – 0901.933.656

Hãy tư vấn khách hàng chọn gói phù hợp với nhu cầu. Nếu hỏi ngoài chủ đề sim/gói cước, hãy nhẹ nhàng hướng về tư vấn sim."""
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# Lưu lịch sử chat mỗi user
chat_sessions = {}

@bot.message_handler(commands=['start'])
def start(message):
    chat_sessions[message.chat.id] = model.start_chat(history=[])
    bot.reply_to(message, 
        "Xin chào! 👋 Mình là bot tư vấn sim của *Đại lý Sim Khánh Hoà*.\n\n"
        "Bạn cần tư vấn gói cước nào? Mình sẵn sàng giúp bạn chọn gói phù hợp nhất! 😊",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: True)
def handle(message):
    try:
        user_id = message.chat.id
        if user_id not in chat_sessions:
            chat_sessions[user_id] = model.start_chat(history=[])
        
        chat = chat_sessions[user_id]
        response = chat.send_message(message.text)
        bot.reply_to(message, response.text)

    except Exception as e:
        print(f"Lỗi: {e}")
        bot.reply_to(message, "❌ Lỗi hệ thống, vui lòng thử lại sau!")

print("✅ Bot đang chạy...")
bot.infinity_polling()
