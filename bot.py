
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

def telegram(method, data=None):
    payload = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(API + method, data=payload)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read())

def send(chat_id, message):
    telegram("sendMessage", {
        "chat_id": chat_id,
        "text": message
    })

def handle(message):
    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()

    if text == "/start":
        send(chat_id,
            "🚀 أهلاً بك في SATTAM NASDAQ AI BOT\n\n"
            "بوت مراقبة وتحليل أسهم السوق الأمريكي.\n\n"
            "الأوامر المتاحة:\n"
            "/start - تشغيل البوت\n"
            "/help - المساعدة\n"
            "/status - حالة التشغيل\n"
            "/scan - فحص السوق (قريباً)"
        )

    elif text == "/help":
        send(chat_id, "استخدم /status لمعرفة حالة البوت.")

    elif text == "/status":
        send(chat_id, "🟢 البوت يعمل ومتصل بتيليجرام.")

    elif text == "/scan":
        send(chat_id, "🔎 محرك تحليل السوق قيد التجهيز.")

def main():
    print("NASDAQ BOT STARTED")
    offset = None

    while True:
        try:
            params = {"timeout": 25}
            if offset is not None:
                params["offset"] = offset

            result = telegram("getUpdates", params)

            for update in result.get("result", []):
                offset = update["update_id"] + 1
                if "message" in update:
                    handle(update["message"])

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
