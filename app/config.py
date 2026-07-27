import os
from dotenv import load_dotenv
load_dotenv()

JWT_SECRET = os.environ["JWT_SECRET"]
DATABASE_URL = os.environ["DATABASE_URL"]
TEMPLATES_DIR = os.environ["TEMPLATES_DIR"]
MOVIES_DIR = os.environ["MOVIES_DIR"]
STATIC_DIR = os.environ["STATIC_DIR"]
