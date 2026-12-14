import os

from dotenv import load_dotenv

load_dotenv()

dev_mode = os.getenv("DEV_MODE", "false").lower() in ("true", "1", "yes", "on")