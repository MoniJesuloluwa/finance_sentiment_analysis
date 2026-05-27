# Reddit Sentiment vs Stock Price  
## A Comparative Analysis of TSLA, GME, and AAPL

---

##  Project Overview
This project analyzes how Reddit sentiment relates to stock price behavior across three high-profile equities:

- **Tesla (TSLA)**
- **GameStop (GME)**
- **Apple (AAPL)**

While social media sentiment is often assumed to influence financial markets, its actual role varies significantly depending on market structure, volatility, and investor composition.  
Using a unified data pipeline and comparative analysis, this project evaluates when Reddit sentiment functions as:

- **Noise**
- **Reaction**
- **Reflection**

rather than as a universal predictive signal.

---

##  Key Questions
- Does Reddit sentiment correlate with daily stock price movements?
- Does sentiment *lead*, *lag*, or simply co-move with price?
- How does sentiment behavior differ between speculative and mature stocks?

---

##  Summary of Findings

| Stock | Market Regime | Sentiment Role | Key Insight |
|------|---------------|----------------|-------------|
| **TSLA** | Growth / Institutional | Noise | High attention does not imply predictive power |
| **GME** | Speculative / Meme | Reaction | Sentiment reacts to price movements with a short lag |
| **AAPL** | Mature / Efficient | Reflection | Sentiment co-moves with fundamentals |

A cross-stock summary figure visually comparing these relationships is included in the comparative report.

---

##  Cross-Stock Summary Figure

![Figure 1: Cross-stock comparison of Reddit sentiment vs stock price](reports/figures/cross_stock_sentiment_comparison.png)

**Figure 1** compares the relationship between Reddit sentiment and stock price across TSLA, GME, and AAPL using scatter plots with linear regression.  
The figure highlights three distinct regimes: no meaningful structure for TSLA, reactive negative association for GME, and a modest positive co-movement for AAPL.

---

##  Project Structure

```
finance_sentiment_analysis/
│
├── data/
│   ├── raw/            # Original datasets (Reddit + stock prices)
│   └── processed/      # Cleaned, merged, and analyzed data
│
├── src/
│   ├── sentiment_processing.py
│   ├── merge_sentiment_prices.py
│   ├── lagged_correlation_analysis.py
│   ├── visualize_sentiment_trends.py
│   └── visualize_cross_stock_summary.py
│
├── reports/
│   ├── tsla_analysis.md
│   ├── gme_analysis.md
│   ├── aapl_analysis.md
│   ├── comparative_analysis.md
│   └── figures/
│       └── cross_stock_sentiment_comparison.png
│
├── notebooks/          # Optional exploratory notebooks
│
├── requirements.txt
└── README.md
```

---

##  Methodology

### 1. Data Collection
- Reddit posts and comments mentioning each stock were sourced from publicly available Kaggle datasets.
- Historical daily stock prices were retrieved using Yahoo Finance.

### 2. Sentiment Analysis
- Text was cleaned and normalized.
- Sentiment scores were computed using **VADER sentiment analysis**.
- Sentiment was aggregated into daily average scores.

### 3. Data Integration
- Daily sentiment scores were merged with daily closing prices.
- Missing values were handled conservatively to avoid bias.

### 4. Analysis Techniques
- Time-series visualization (price vs sentiment)
- Scatter regression (same-day correlation)
- Lagged correlation analysis (±7 days)
- Cross-stock comparative visualization

---

##  Reports
Detailed written analyses are available in the `reports/` directory:

- `tsla_analysis.md`
- `gme_analysis.md`
- `aapl_analysis.md`
- `comparative_analysis.md`

Each report explains results, interpretation, and implications in detail.

---

##  Limitations
- Reddit represents only one segment of investor sentiment.
- Sentiment is aggregated daily; intraday effects are not captured.
- VADER does not capture sarcasm or domain-specific financial language.

---

##  Future Work
- Extend analysis to additional social platforms (e.g. Twitter/X).
- Analyze sentiment during different market cycles.
- Incorporate volatility and trading volume.
- Experiment with finance-tuned sentiment models.

---

##  Setup Instructions

```bash
git clone <your-repository-url>
cd finance_sentiment_analysis
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

##  Final Note
This project demonstrates that **social sentiment is not a universal market signal**.  
Its relevance depends on the underlying market regime—speculative, growth-oriented, or mature.

Rather than overclaiming predictive power, this analysis focuses on **understanding when sentiment matters and when it does not**.

---

*Built with Python, Pandas, and Matplotlib.*
