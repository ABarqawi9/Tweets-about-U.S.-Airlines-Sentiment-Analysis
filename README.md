# U.S. Airlines Tweets: Sentiment Analysis

How do travelers feel about their airlines? This project uses natural language processing to classify 14,640 tweets about six U.S. airlines as positive, neutral or negative, then compares the results by airline.

![Bar chart of positive, neutral and negative tweet counts for each airline](images/sentiment-by-airline.png)

## Results

| Airline | Positive | Neutral | Negative |
| --- | ---: | ---: | ---: |
| United | 1,366 | 1,171 | 1,285 |
| US Airways | 903 | 922 | 1,088 |
| American | 968 | 828 | 963 |
| Southwest | 1,081 | 745 | 594 |
| Delta | 916 | 782 | 524 |
| Virgin America | 211 | 180 | 113 |

- **US Airways** is the only airline with more negative tweets than positive ones.
- **Southwest, Delta and Virgin America** have the most favorable balance, with well over 1.5 positive tweets for every negative one.

These labels come from the model. Rule-based sentiment analysis can miss sarcasm and context, so the results are best read as overall trends.

## How it works

1. Load the tweets with pandas and keep the airline and text columns.
2. Score each tweet with **VADER**, a sentiment tool designed for social media text.
3. Label the tweet from its score: `0.2` or higher is positive, `-0.2` or lower is negative, and anything between is neutral.
4. Print sample tweets for each airline and plot the overall distribution.

## Built with

Python, NLTK (VADER), pandas, Matplotlib and seaborn

## Run it locally

```bash
git clone https://github.com/ABarqawi9/Tweets-about-U.S.-Airlines-Sentiment-Analysis.git
cd Tweets-about-U.S.-Airlines-Sentiment-Analysis
python3 -m venv .venv
source .venv/bin/activate
pip install pandas nltk matplotlib seaborn
cp "Tweets dataset.csv" Tweets.csv
python nlp.py
```

The copy step is needed because the script loads the data from a file named `Tweets.csv`. On Windows, use `python` instead of `python3` and activate the environment with `.venv\Scripts\activate`.

The first run downloads the VADER word list, so you'll need an internet connection. If that download fails with a certificate error on macOS, run these commands and try again:

```bash
pip install certifi
export SSL_CERT_FILE=$(python -m certifi)
```

## Repository contents

- [`nlp.py`](nlp.py): the analysis script
- [`Tweets dataset.csv`](Tweets%20dataset.csv): the dataset
- [`NLP Project Report.pdf`](NLP%20Project%20Report.pdf): the written report
- [`Tweets about U.S. Airlines  Sentiment Analysis.pdf`](Tweets%20about%20U.S.%20Airlines%20%20Sentiment%20Analysis.pdf): the presentation slides

## Data source

[Airline Twitter sentiment data](https://www.kaggle.com/code/benhamner/exploring-airline-twitter-sentiment-data/input) on Kaggle

## Author

**Abdelrahman Barqawi** · [GitHub](https://github.com/ABarqawi9)
