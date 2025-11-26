# AutoNewsDigest

**AutoNewsDigest** is an automated news summarization and insight dashboard pipeline.
It fetches news from multiple sources, processes the text, generates summaries using GPT, and visualizes trends and sentiment over time.

---

## Features

* Fetch latest news articles from APIs and RSS feeds
* Clean and categorize articles by topic
* Sentiment analysis using TextBlob or Vader
* Summarization using OpenAI GPT API
* Interactive dashboard with Streamlit
* PDF digest generation of trending topics and summaries
* CLI commands for easy automation:

  * `fetch-news` → grab latest articles
  * `summarize` → generate summaries via LLM
  * `report` → generate PDF + dashboard reports

---

## Architecture

```
News APIs / RSS Feeds → Extract → Transform (clean, categorize, sentiment) → LLM Summaries → Store in DB → Dashboard / PDF Reports
```

---

## Tech Stack

* **Python**: requests, pandas, SQLAlchemy, matplotlib/seaborn, Streamlit
* **LLM**: OpenAI GPT API for summarization
* **NLP**: TextBlob, Vader, spaCy, NLTK (optional)
* **Database**: SQLite (lightweight) or PostgreSQL
* **Reporting**: FPDF or ReportLab for PDF generation

---

## Installation

1. Clone the repo:

```bash
git clone https://github.com/yourusername/AutoNewsDigest.git
cd AutoNewsDigest
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add your API keys and DB settings in `config.py`.

---

## Usage

Run commands from the CLI:

```bash
python main.py fetch-news
python main.py summarize
python main.py report
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

---

## Folder Overview

* `extract/` → scripts to fetch news
* `transform/` → clean, categorize, analyze sentiment
* `summarize/` → GPT-powered article summaries
* `dashboard/` → Streamlit dashboard
* `reports/` → generated PDF digests
* `utils/` → helper functions
* `data/` → raw and processed datasets
* `db/` → database storage

---

## Contribution

Feel free to fork and contribute! Pull requests for adding new news sources, improving summarization, or dashboard features are welcome.

---

## License

MIT License
