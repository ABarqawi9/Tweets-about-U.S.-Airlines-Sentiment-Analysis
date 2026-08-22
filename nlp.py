import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import seaborn as sns


# Download VADER
nltk.download('vader_lexicon')


sia = SentimentIntensityAnalyzer()


# Function to get sentiment
def get_sentiment(text):
    score = sia.polarity_scores(text)['compound']
    if score >= 0.2:
        return 'positive'
    elif score <= -0.2:
        return 'negative'
    else:
        return 'neutral'


# Load the data
df = pd.read_csv('Tweets.csv')
df = df[['airline', 'text']].dropna()


df['sentiment'] = df['text'].apply(get_sentiment)


different_airlines = df['airline'].unique()


for every_airline in different_airlines:
    print("\n~### Airline:", every_airline, "###~")
    sample_airline_data = df[df['airline'] == every_airline].sample(2, random_state=15)


    for i, every_row in sample_airline_data.iterrows():
        print("Review:", every_row['text'])
        print("Sentiment:", every_row['sentiment'])
        print("-" * 30)


plt.figure(figsize=(12, 6))
sns.countplot(data=df, x='airline', hue='sentiment', palette='Set2')
plt.title('Sentiment Distribution by Airline')
plt.xlabel('Airline')
plt.ylabel('Tweet Count')
plt.legend(title='Sentiment')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
