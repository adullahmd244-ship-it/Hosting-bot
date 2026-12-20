# -*- coding: utf-8 -*-
# Launcher — হোস্টিং সার্ভিস main.py খোঁজে, তাই এই ফাইল host_bot.py চালু করে দেয়।
# টোকেন: HOST_BOT_TOKEN অথবা BOT_TOKEN (হোস্টিং বট এটাই দেয়) — দুটোর যেকোনোটা চলবে।
import os

_t = os.environ.get("BOT_TOKEN") or os.environ.get("TOKEN")
if _t:  # খালি মান সেট করলে .env-এর token আর পড়া হয় না
    os.environ.setdefault("HOST_BOT_TOKEN", _t)

from host_bot import main  # noqa: E402

if __name__ == "__main__":
    main()
