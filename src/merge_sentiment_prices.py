import os
import argparse
import pandas as pd
import yfinance as yf
from datetime import datetime

def load_sentiment_data(ticker):
    """Load processed sentiment CSV and average sentiment by day."""
    path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment.csv")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Sentiment file not found: {path}")

    print(f"📄 Loading sentiment data: {path}")
    df = pd.read_csv(path)

    # Detect correct date column
    date_col = None
    for col in ["created_utc", "created", "created_date", "date", "timestamp"]:
        if col in df.columns:
            date_col = col
            break

    if not date_col:
        raise ValueError("No date column found in sentiment file (expected 'created_utc', 'created', or 'timestamp').")

    # Convert to datetime (handle Unix timestamps and strings)
    if "utc" in date_col or df[date_col].dtype in ["int64", "float64"]:
        df["date"] = pd.to_datetime(df[date_col], unit="s", errors="coerce")
    else:
        df["date"] = pd.to_datetime(df[date_col], errors="coerce")

    df.dropna(subset=["date"], inplace=True)
    df["date"] = df["date"].dt.date

    # Group by day, average sentiment
    daily_sentiment = df.groupby("date")["sentiment_score"].mean().reset_index()
    daily_sentiment.rename(columns={"sentiment_score": "avg_sentiment"}, inplace=True)

    print(f"✅ Processed {len(daily_sentiment)} daily sentiment entries.")
    return daily_sentiment

def load_stock_data(ticker, start, end):
    print(f"📈 Fetching {ticker} stock data from {start} to {end}...")
    df = yf.download(ticker, start=start, end=end)

    # Flatten MultiIndex columns if necessary
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = ['_'.join(col).strip() for col in df.columns.values]

    df.reset_index(inplace=True)
    df["Date"] = pd.to_datetime(df["Date"]).dt.date

    # Try to find Close and Volume columns dynamically
    close_col = next((c for c in df.columns if "Close" in c), None)
    volume_col = next((c for c in df.columns if "Volume" in c), None)

    if not close_col or not volume_col:
        raise ValueError(f"Could not detect Close/Volume columns in downloaded data: {df.columns.tolist()}")

    return df[["Date", close_col, volume_col]].rename(columns={close_col: "Close", volume_col: "Volume"})

def merge_data(sentiment_df, price_df):
    """Merge sentiment and stock price data on date."""
    merged = pd.merge(price_df, sentiment_df, how="left", left_on="Date", right_on="date")
    merged.drop(columns=["date"], inplace=True)
    return merged


def save_merged_data(ticker, merged_df):
    """Save merged dataset."""
    os.makedirs("data/processed", exist_ok=True)
    out_path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment_price.csv")
    merged_df.to_csv(out_path, index=False)
    print(f"💾 Saved merged sentiment + price data to {out_path}")
    print(merged_df.head())


def parse_args():
    parser = argparse.ArgumentParser(description="Merge sentiment data with stock prices.")
    parser.add_argument("--ticker", type=str, required=True, help="Ticker symbol, e.g. GME, TSLA, AAPL")
    parser.add_argument("--start", type=str, default="2021-01-01", help="Start date for price data (YYYY-MM-DD)")
    parser.add_argument("--end", type=str, default=datetime.today().strftime("%Y-%m-%d"), help="End date for price data (YYYY-MM-DD)")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    ticker = args.ticker.upper()

    sentiment_df = load_sentiment_data(ticker)
    price_df = load_stock_data(ticker, args.start, args.end)
    merged_df = merge_data(sentiment_df, price_df)
    save_merged_data(ticker, merged_df)
