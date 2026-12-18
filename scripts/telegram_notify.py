#!/usr/bin/env python3
"""
scripts/telegram_notify.py
Sender en struktureret Wine Dude / VinVerdenenRundt opdatering til Telegram,
så nye artikler lynhurtigt kan deles på Instagram med ét klik til Canva + copy-paste af caption.
"""

import os
import json
import urllib.request
import urllib.parse

def get_telegram_credentials():
    env_path = os.path.expanduser("~/.hermes/.env")
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    
    if not token and os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("TELEGRAM_BOT_TOKEN="):
                    token = line.strip().split("=", 1)[1].strip("\"' ")
                    break

    chat_id = os.environ.get("TELEGRAM_HOME_CHANNEL", "9021075474")
    return token, chat_id

def send_wine_dude_notification(title, article_url, canva_url=None, caption=None, hashtags=None):
    token, chat_id = get_telegram_credentials()
    if not token or not chat_id:
        print("⚠️ Telegram token eller chat_id mangler. Springer notifikation over.")
        return False

    message_lines = [
        f"🍇 *NY VINARTIKEL & WINE DUDE POST KLAR!*",
        f"",
        f"📖 *Artikel:* {title}",
        f"🌐 *Web:* {article_url}",
    ]

    if canva_url:
        message_lines.extend([
            f"",
            f"🎨 *Canva Design (klar til Instagram):*",
            f"👉 [Åbn og del fra Canva]({canva_url})"
        ])

    if caption:
        message_lines.extend([
            f"",
            f"📝 *Instagram Caption (tryk for at kopiere):*",
            f"```text\n{caption.strip()}\n```"
        ])

    if hashtags:
        tags_str = hashtags if isinstance(hashtags, str) else " ".join(hashtags)
        message_lines.extend([
            f"",
            f"🏷️ *Hashtags:*",
            f"```text\n{tags_str.strip()}\n```"
        ])

    text = "\n".join(message_lines)
    api_url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }).encode("utf-8")

    try:
        req = urllib.request.Request(api_url, data=payload)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("ok"):
                print("📲 Telegram-notifikation sendt til Klaus!")
                return True
            else:
                print(f"⚠️ Telegram API fejl: {data}")
                return False
    except Exception as e:
        print(f"⚠️ Kunne ikke sende Telegram-notifikation: {e}")
        return False

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Send Wine Dude notifikation til Telegram")
    parser.add_argument("--title", required=True)
    parser.add_argument("--url", required=True)
    parser.add_argument("--canva", default=None)
    parser.add_argument("--caption", default=None)
    parser.add_argument("--hashtags", default=None)
    args = parser.parse_args()

    send_wine_dude_notification(
        title=args.title,
        article_url=args.url,
        canva_url=args.canva,
        caption=args.caption,
        hashtags=args.hashtags
    )
