import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
import os

def load_data(ticker):
    path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment_price.csv")
    if not os.path.exists(path):
        raise FileNotFoundError(f"No merged data for {ticker}. Run merge_sentiment_prices.py first.")
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    df.sort_values("Date", inplace=True)
    df.dropna(subset=["avg_sentiment", "Close"], inplace=True)
    return df

# --- Visualization 1: Dual-Axis with Shaded Sentiment Zones ---
def plot_shaded_dual_axis(df, ticker):
    df["price_smooth"] = df["Close"].rolling(7).mean()
    df["sentiment_smooth"] = df["avg_sentiment"].rolling(7).mean()

    fig, ax1 = plt.subplots(figsize=(11,6))
    ax1.plot(df["Date"], df["price_smooth"], color="tab:blue", label="Price (7d avg)")
    ax1.set_ylabel("Stock Price (USD)", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    ax2 = ax1.twinx()
    ax2.plot(df["Date"], df["sentiment_smooth"], color="tab:orange", linestyle="--", label="Sentiment (7d avg)")
    ax2.fill_between(df["Date"], 0, df["sentiment_smooth"],
                     where=df["sentiment_smooth"]>0, color="orange", alpha=0.1)
    ax2.fill_between(df["Date"], 0, df["sentiment_smooth"],
                     where=df["sentiment_smooth"]<0, color="red", alpha=0.1)
    ax2.set_ylabel("Sentiment Score", color="tab:orange")
    ax2.tick_params(axis="y", labelcolor="tab:orange")

    plt.title(f"{ticker} — Reddit Sentiment vs Stock Price (Shaded Zones)")
    plt.tight_layout()

    output_path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment_shaded.png")
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"✅ Saved shaded sentiment chart to {output_path}")

# --- Visualization 2: Scatter Plot with Regression ---
def plot_sentiment_correlation(df, ticker):
    plt.figure(figsize=(8,6))
    sns.regplot(data=df, x="avg_sentiment", y="Close", scatter_kws={"alpha":0.5}, line_kws={"color":"red"})
    corr = df["avg_sentiment"].corr(df["Close"])
    plt.title(f"{ticker} — Sentiment vs Price Correlation (r = {corr:.3f})")
    plt.xlabel("Average Daily Sentiment")
    plt.ylabel("Stock Close Price (USD)")
    plt.tight_layout()

    output_path = os.path.join("data", "processed", f"{ticker.lower()}_sentiment_scatter.png")
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"✅ Saved correlation scatter plot to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create visualizations for sentiment vs stock data.")
    parser.add_argument("--ticker", type=str, required=True, help="Stock ticker symbol, e.g., TSLA, GME, AAPL")
    args = parser.parse_args()

    df = load_data(args.ticker)
    plot_shaded_dual_axis(df, args.ticker)
    plot_sentiment_correlation(df, args.ticker)
