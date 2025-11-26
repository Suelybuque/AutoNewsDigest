import os

# ----------------------
# Database configuration
# ----------------------
DB_PATH = "db/news.db"  # SQLite database file path

# ----------------------
# News API configuration
# ----------------------
NEWS_API_KEY = os.getenv("NEWS_API_KEY")  # get from environment variable
NEWS_API_URL = "https://newsapi.org/v2/top-headlines"
NEWS_PAGE_SIZE = 50
NEWS_LANGUAGE = "en"

# ----------------------
# LLM configuration
# ----------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # get from environment variable
MODEL_NAME = "gpt-4"

# ----------------------
# General paths
# ----------------------
RAW_DATA_PATH = "data/raw/"
PROCESSED_DATA_PATH = "data/processed/"
REPORTS_PATH = "reports/"
