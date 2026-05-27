import pandas as pd
import argparse
import os

def lagged_correlation(ticker, max_lag=7):
    path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment_price.csv")
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    df.sort_values("Date", inplace=True)
    df.dropna(subset=["avg_sentiment", "Close"], inplace=True)

    # Calculate daily price change (%)
    df["price_change"] = df["Close"].pct_change()

    results = []
    for lag in range(-max_lag, max_lag + 1):
        shifted = df["avg_sentiment"].shift(lag)
        corr = df["price_change"].corr(shifted)
        results.append({"lag_days": lag, "correlation": corr})

    corr_df = pd.DataFrame(results)
    output_path = os.path.join("data", "processed", f"{ticker.lower()}_lagged_correlation.csv")
    corr_df.to_csv(output_path, index=False)

    # Display summary
    best_row = corr_df.iloc[corr_df["correlation"].abs().idxmax()]
    direction = "leads" if best_row["lag_days"] > 0 else "lags"
    print(f"✅ Saved lag correlation data to {output_path}")
    print(f"📊 Highest correlation: {best_row['correlation']:.3f} when sentiment {direction} price by {abs(best_row['lag_days'])} day(s)")
    print("\nLag Correlation Summary:")
    print(corr_df)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze lagged correlation between sentiment and stock price")
    parser.add_argument("--ticker", type=str, required=True, help="Ticker symbol, e.g. GME, TSLA, AAPL")
    parser.add_argument("--max_lag", type=int, default=7, help="Maximum number of lag days to test")
    args = parser.parse_args()
    lagged_correlation(args.ticker, args.max_lag)