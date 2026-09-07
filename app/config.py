import os
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
TEMPLATES_DIR = os.environ["TEMPLATES_DIR"]
MOVIES_DIR = os.environ["MOVIES_DIR"]
STATIC_DIR = os.environ["STATIC_DIR"]

AUTH_SERVICE_URL = os.environ["AUTH_SERVICE_URL"]
APP_URL = os.environ["APP_URL"]
