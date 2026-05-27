import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

print("🚀 Script started")

# Ensure output directory exists
output_dir = Path("reports/figures")
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "cross_stock_sentiment_comparison.png"

STOCKS = ["TSLA", "GME", "AAPL"]

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for ax, ticker in zip(axes, STOCKS):
    csv_path = Path(f"data/processed/{ticker.lower()}_sentiment_price.csv")
    print(f"📄 Loading {csv_path}")

    if not csv_path.exists():
        print(f"❌ File not found: {csv_path}")
        continue

    df = pd.read_csv(csv_path)
    print(f"✅ Loaded {len(df)} rows for {ticker}")

    df = df.dropna(subset=["avg_sentiment", "Close"])
    print(f"🧹 After dropna: {len(df)} rows")

    x = df["avg_sentiment"]
    y = df["Close"]

    if len(x) == 0:
        print(f"⚠️ No valid data for {ticker}")
        continue

    r = x.corr(y)
    print(f"📊 {ticker} correlation: {r:.3f}")

    ax.scatter(x, y, alpha=0.5)
    m, b = np.polyfit(x, y, 1)
    ax.plot(x, m * x + b)

    ax.set_title(f"{ticker}\nCorrelation: {r:.3f}")
    ax.set_xlabel("Average Daily Sentiment")
    ax.set_ylabel("Stock Close Price (USD)")

plt.suptitle("Cross-Stock Comparison: Reddit Sentiment vs Stock Price")
plt.tight_layout()

print(f"💾 Saving figure to {output_path}")
plt.savefig(output_path, dpi=300)
plt.close()

print("✅ Done. Figure saved.")