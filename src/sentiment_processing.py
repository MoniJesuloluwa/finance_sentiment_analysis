import os
import re
import argparse
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from nltk.corpus import stopwords

# Initialize VADER
analyzer = SentimentIntensityAnalyzer()
stop_words = set(stopwords.words("english"))

def clean_text(text):
    """Clean Reddit text: remove URLs, punctuation, emojis, and stopwords."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)  # remove URLs
    text = re.sub(r"[^a-zA-Z\s]", "", text)  # keep only letters
    words = [word for word in text.split() if word not in stop_words]
    return " ".join(words)

def analyze_sentiment(df, text_column):
    """Apply VADER sentiment to a text column."""
    scores = df[text_column].apply(lambda x: analyzer.polarity_scores(str(x))["compound"])
    df["sentiment_score"] = scores
    return df

def process_reddit_data(ticker):
    raw_dir = "data/raw"
    processed_dir = "data/processed"

    # Automatically find matching files
    post_file = next((f for f in os.listdir(raw_dir) if ticker.lower() in f and "posts" in f), None)
    comment_file = next((f for f in os.listdir(raw_dir) if ticker.lower() in f and "comments" in f), None)

    if not post_file or not comment_file:
        print(f"❌ Could not find matching files for {ticker} in {raw_dir}")
        return

    print(f"✅ Found files:\n - Posts: {post_file}\n - Comments: {comment_file}")

    # Load both
    posts = pd.read_csv(os.path.join(raw_dir, post_file))
    comments = pd.read_csv(os.path.join(raw_dir, comment_file))

    # Combine (keeping only text-relevant columns)
    posts["source"] = "post"
    comments["source"] = "comment"
    df = pd.concat([posts, comments], ignore_index=True)

    # Determine which column has text
    text_column = "selftext" if "selftext" in df.columns else "body" if "body" in df.columns else None
    if not text_column:
        raise ValueError("Could not detect text column (expected 'selftext' or 'body').")

    # Clean text
    print("🧹 Cleaning text...")
    df["cleaned_text"] = df[text_column].apply(clean_text)

    # Drop empty rows
    df = df[df["cleaned_text"].str.strip() != ""]

    # Analyze sentiment
    print("🧠 Analyzing sentiment...")
    df = analyze_sentiment(df, "cleaned_text")

    # Save processed version
    os.makedirs(processed_dir, exist_ok=True)
    output_path = os.path.join(processed_dir, f"{ticker.lower()}_sentiment.csv")
    df.to_csv(output_path, index=False)

    print(f"✅ Saved processed sentiment data to {output_path}")
    print(df[["cleaned_text", "sentiment_score"]].head())

def parse_args():
    parser = argparse.ArgumentParser(description="Clean and analyze Reddit sentiment for a stock.")
    parser.add_argument("--ticker", type=str, required=True, help="Ticker symbol, e.g. TSLA, AAPL, GME")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    process_reddit_data(args.ticker)
