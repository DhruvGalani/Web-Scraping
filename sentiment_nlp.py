# sentiment_nlp.py — VADER + TextBlob

import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from textblob import TextBlob
import re

# Run once to download
nltk.download('vader_lexicon')
nltk.download('stopwords')

sia = SentimentIntensityAnalyzer()

def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text.lower())
    return text.strip()

def get_sentiment(text):
    scores = sia.polarity_scores(text)
    c = scores['compound']
    label = 'Positive' if c >= 0.05 else ('Negative' if c <= -0.05 else 'Neutral')
    blob = TextBlob(text)
    return {
        'compound'     : c,
        'sentiment'    : label,
        'polarity'     : round(blob.sentiment.polarity, 3),
        'subjectivity' : round(blob.sentiment.subjectivity, 3)
    }

# Apply to dataset
df = pd.read_csv('raw_reviews.csv')
df['clean'] = df['review'].apply(clean_text)
results = df['review'].apply(lambda x: pd.Series(get_sentiment(x)))
df = pd.concat([df, results], axis=1)

print(df['sentiment'].value_counts())
df.to_csv('reviews_sentiment.csv', index=False)
print("Saved: reviews_sentiment.csv")