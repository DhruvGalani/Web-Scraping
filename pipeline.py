# pipeline.py — Charts + Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import nltk
from nltk.corpus import stopwords

df = pd.read_csv('reviews_sentiment.csv')
stop = set(stopwords.words('english'))

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Sentiment Analysis Report — Dhruv Galani', fontsize=14)

# 1. Sentiment pie
cnt = df['sentiment'].value_counts()
axes[0,0].pie(cnt, labels=cnt.index,
    colors=['#3d7a5e','#b84040','#6b7fa8'], autopct='%1.1f%%')
axes[0,0].set_title('Sentiment Distribution')

# 2. Compound score histogram
axes[0,1].hist(df['compound'], bins=30, color='#c9783a')
axes[0,1].axvline(0.05, color='#3d7a5e', linestyle='--')
axes[0,1].axvline(-0.05, color='#b84040', linestyle='--')
axes[0,1].set_title('VADER Compound Score')

# 3. Top 10 positive words
pos_words = ' '.join(df[df['sentiment']=='Positive']['clean']).split()
pos_words = [w for w in pos_words if w not in stop and len(w)>3]
top_pos = pd.Series(Counter(pos_words).most_common(10))
kw_df = pd.DataFrame(top_pos, columns=['word','count'])
kw_df.plot(kind='barh', x='word', y='count', ax=axes[1,0], color='#3d7a5e', legend=False)
axes[1,0].set_title('Top Positive Keywords')

# 4. Rating vs Sentiment
cross = pd.crosstab(df['rating'], df['sentiment'], normalize='index') * 100
cross.plot(kind='bar', ax=axes[1,1],
    color=['#b84040','#6b7fa8','#3d7a5e'], stacked=True)
axes[1,1].set_title('Rating vs Sentiment %')

plt.tight_layout()
plt.savefig('sentiment_report.png', dpi=120)
print("Saved: sentiment_report.png")