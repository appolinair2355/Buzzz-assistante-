# config.py — Credentials du bot (préconfigurés)
import os

TELEGRAM_API_ID    = int(os.environ.get("TELEGRAM_API_ID",    "30696801"))
TELEGRAM_API_HASH  = os.environ.get("TELEGRAM_API_HASH",       "34c7cd25e847bf6204d09575bcc32e95")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN",      "8702613465:AAGoy6UfdyybXlLcj0jVMt09R-fdN_zYWpk")
ADMIN_ID           = int(os.environ.get("ADMIN_ID",            "8649780855"))
PHONE_NUMBER       = os.environ.get("PHONE_NUMBER",            "")
PORT               = int(os.environ.get("PORT",                "5000"))
GROQ_API_KEY       = os.environ.get("GROQ_API_KEY",            "")
GEMINI_API_KEY     = os.environ.get("GEMINI_API_KEY",          "")
TELEGRAM_SESSION   = os.environ.get("TELEGRAM_SESSION",        "")
