from dotenv import load_dotenv

import os

load_dotenv()

USE_MOCK = os.getenv('USE_MOCK', 'true').lower() == 'true'
VIEW_POINT_URL = os.getenv('VIEW_POINT_URL', '')
DATABASE_URL = os.getenv('DATABASE_URL', '')
GMAIL_USER = os.getenv('GMAIL_USER', '')
GMAIL_PASSWORD = os.getenv('GMAIL_PASSWORD', '')
