import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
UI_BASE_URL = os.getenv("UI_BASE_URL")
TOKEN = os.getenv("TOKEN")
COLUMN_ID = os.getenv("COLUMN_ID")
LOGIN = os.getenv("LOGIN")
PASSWORD = os.getenv("PASSWORD")
