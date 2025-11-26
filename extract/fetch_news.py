import requests
import pandas as pd
import sqlite3
import os
from config import NEWS_API_KEY, NEWS_API_URL, NEWS_PAGE_SIZE, NEWS_LANGUAGE, RAW_DATA_PATH, DB_PATH

def fetch_news():
    params={
        'apiKey': NEWS_API_KEY,
        'pageSize': NEWS_PAGE_SIZE,
        'language': NEWS_LANGUAGE
    }

    response = requests.get(NEWS_API_URL, params= params)
    if response.status_code !=200:
        raise Exception(f"News request failed: {response.status_code}")

    data = response.json()
    articles= data.get('articles', [])

    #Flatten source field and create dataFrame
    for article in articles:
        article['source']= article['source']['name']

    df= pd.DataFrame(articles)

    df= df[['source', 'author', 'title', 'description',  'content', 'url', 'publichedAt']]

    #Save raw file
    if not os.path.exists(RAW_DATA_PATH):
        os.makedirs(RAW_DATA_PATH)
    df.to_csv(os.path.join(RAW_DATA_PATH, 'newsapi_saw.csv'), index= False)

    #Insert into db
    conn= sqlite3.connect(DB_PATH)
    cursor= conn.cursor()
    for _, row in df.iterrows():
        try:
            cursor.execute("""
            INSERT OR IGNORE INTO ARTICLES (source, author, title, description, content, url, publishedAt)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
(row.source, row.author, row.title, row.description, row.content, row.url, row.publishedAt))
        except Exception as e:
            print(f"Error inserting article: {e}")

        conn.commit()
        conn.close()

        print(f"Fetched and stored {len(df)} articles.")

    if __name__== "__main__":
        fetch_news()



