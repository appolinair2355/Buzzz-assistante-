# config.py — Credentials du bot (préconfigurés)
import os

TELEGRAM_API_ID    = int(os.environ.get("TELEGRAM_API_ID",    "39584726"))
TELEGRAM_API_HASH  = os.environ.get("TELEGRAM_API_HASH",       "9eb5663a15f9e7c9268031d8eb50ec0f")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN",      "7575616039:AAGbZrsCivM81uaCDc0qIaVoyUJJ_kSY7No")
ADMIN_ID           = int(os.environ.get("ADMIN_ID",            "7978280460"))
PHONE_NUMBER       = os.environ.get("PHONE_NUMBER",            "")
PORT               = int(os.environ.get("PORT",                "10000"))
GROQ_API_KEY       = os.environ.get("GROQ_API_KEY",            "")
GEMINI_API_KEY     = os.environ.get("GEMINI_API_KEY",          "")
TELEGRAM_SESSION   = os.environ.get("TELEGRAM_SESSION",        "1BJWap1sBu0pi7M-5H0k4FgrfGuNhhpmcPizFHOc-XF931XG5Rs67R_ROL4uvFJr0rWFMOum2VtWBMSzoaOPN7FJBfU8LKHNS18OqiTFWT8CuHvUjmYM5R2UOfxNYVwXq1xgiced-P_TVDXse-5Jg3TrpQvgiRWtOyG3LJVV-KU77dAD224HaF5z1M7nIevvpNEkDvMQy8wM7CYRWGLIDxXixiyFhP4bXke73bW4HYTPyG37U2e3ayV4AnFnziYgURO1g6ddAgiT6_vz5Mu-ytLokakP_FtwHH51-QIi12MCStromEaJkahP2AqxbHth6-L7mCfPAsW-lvkjPdHvv2Is2nyYVZgc=")
