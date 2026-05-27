import pandas as pd
import matplotlib.pyplot as plt
import argparse
import os

def plot_lag_correlation(ticker):
    path = os.path.join("data", "processed", f"{ticker.lower()}_lagged_correlation.csv")
    df = pd.read_csv(path)

    plt.figure(figsize=(9,5))
    plt.bar(df["lag_days"], df["correlation"], color="steelblue")
    plt.axhline(0, color="black", linewidth=0.8)

    plt.title(f"{ticker} — Lagged Correlation (Sentiment vs Price)")
    plt.xlabel("Lag Days (negative = sentiment lags price)")
    plt.ylabel("Correlation")

    output_path = os.path.join("data", "processed", f"{ticker.lower()}_lagged_correlation.png")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"✅ Saved lag correlation plot to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", required=True)
    args = parser.parse_args()

    plot_lag_correlation(args.ticker)
