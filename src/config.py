import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    DEFAULT_PROVIDER = os.getenv("DEFAULT_PROVIDER", "groq")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

config = Config()
