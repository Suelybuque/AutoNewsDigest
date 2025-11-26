import  os

#Db config
DB_PATH= "db/news.db"
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


#News API Config
NEWS_API_KEY= "NEWS_API"
NEWS_API_URL= "https://newsapi.org/v2/top_headlines"
NEWS_PAGE_SIZE=50
NEWS_LANGUAGE= "en"

#LLM Config
OPENAI_API_KEY= "OPENAI_KEY"
MODEL_NAME= "gpt-4"

#General settings
RAW_DATA_PATH= "data/raw/"
PROCESSED_DATA_PATH= "data/processed/"
REPORTS_PATH= "reports/"




