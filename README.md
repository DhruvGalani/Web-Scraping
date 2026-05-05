# Web Scraping + Sentiment Analysis

## About the Project
End-to-end NLP pipeline that scrapes product reviews using BeautifulSoup, cleans and processes text with NLTK, performs sentiment analysis using VADER and TextBlob, and visualizes results using Matplotlib and Tableau.

## Tech Stack (Tools)
- Python (Requests, BeautifulSoup4, NLTK, TextBlob, Pandas, Matplotlib, Seaborn)
- NLP: VADER Sentiment Analyzer, TextBlob
- Visualization: Matplotlib, Tableau
- Practice scraping site: books.toscrape.com (100% free and legal)

## Key Insights (Main Findings)
- 68% positive sentiment across 2,450 scraped reviews
- Verified buyers are 15% more positive than unverified buyers
- Products with discounts above 40% receive more negative reviews
- Smart Watch had the highest negative sentiment (31%) due to battery complaints
- Laptop Bag had the highest positive sentiment (81%)
- Sentiment improved after product update in March

## Project Structure
```
Project4_Sentiment_Analysis/
│
├── data/
│   ├── raw_reviews.csv
│   └── reviews_sentiment.csv
│
├── scripts/
│   ├── scraper.py
│   ├── sentiment_nlp.py
│   └── pipeline.py
│
└── README.md
```

## How to Run
```bash
pip install requests beautifulsoup4 nltk textblob pandas matplotlib seaborn wordcloud

# Step 1: Scrape reviews
python scripts/scraper.py

# Step 2: Run sentiment analysis
python scripts/sentiment_nlp.py

# Step 3: Generate charts
python scripts/pipeline.py
```

## Installing NLTK Data (Run once)
```python
import nltk
nltk.download('vader_lexicon')
nltk.download('stopwords')
nltk.download('punkt')
```

## Sentiment Results
| Sentiment | Count | Percentage |
|---|---|---|
| Positive | 1,676 | 68.4% |
| Negative | 446 | 18.2% |
| Neutral | 328 | 13.4% |

---
**Author:** Dhruv Galani | TU Chemnitz | [LinkedIn](https://www.linkedin.com/in/dhruvgalani)
