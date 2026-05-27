# TSLA — Reddit Sentiment vs Stock Price Analysis  
**Period:** July 5, 2021 – July 4, 2022

---

## 1. Overview
This analysis examines the relationship between Reddit sentiment and Tesla’s stock price over a one-year period.  
Reddit posts and comments mentioning Tesla were processed using sentiment analysis and aggregated into daily sentiment scores, which were then merged with Tesla’s daily closing stock prices.

- **Data sources:**  
  - Reddit posts and comments (Kaggle dataset)  
  - TSLA historical price data (Yahoo Finance)  
- **Methodology:**  
  - Text cleaning and sentiment scoring  
  - Daily aggregation of sentiment  
  - Rolling averages for trend visualization  
  - Correlation and regression analysis  

---

## 2. Sentiment and Price Trends
A dual-axis time-series visualization was used to compare Tesla’s stock price with a 7-day rolling average of Reddit sentiment.

The results show that Tesla’s stock price experienced pronounced regime changes during the period, including a sharp rally in late 2021 followed by increased volatility and decline in early-to-mid 2022.  
In contrast, Reddit sentiment fluctuated within a relatively narrow band, even during periods of significant price movement.

While spikes in sentiment often appeared near major price events, they did not consistently precede price changes.

![Figure: TSLA sentiment vs stock price (7-day rolling average)](../data/processed/tsla_sentiment_shaded.png)

---

## 3. Correlation Analysis
A scatter plot with linear regression was used to examine the statistical relationship between daily sentiment and stock price.

- **Pearson correlation:** **r = −0.018**

This value indicates no meaningful linear relationship between Reddit sentiment and Tesla’s stock price on a daily basis.  
The near-flat regression line and wide dispersion of data points further reinforce the absence of predictive power.

---

## 4. Interpretation
Despite Tesla’s strong presence and engagement on Reddit, sentiment did not function as a reliable indicator of price movement during this period.  
Instead, Reddit discussions appeared largely reactive, intensifying in response to notable price movements or external events rather than anticipating them.

This suggests that Tesla’s stock behavior during this timeframe was driven primarily by broader market forces, institutional activity, and company-specific fundamentals rather than social sentiment dynamics.

---

## 5. Conclusion
Reddit sentiment surrounding TSLA from July 2021 to July 2022 exhibited high variability but negligible correlation with stock price movements.  
These findings indicate that, for Tesla, social media sentiment alone is insufficient as a short-term trading signal and serves more as a reflection of market narrative than a driver of price action.

---

### Output Files
- `data/processed/tsla_sentiment_plot.png`
- `data/processed/tsla_sentiment_shaded.png`
- `data/processed/tsla_sentiment_scatter.png`
- `data/processed/tsla_sentiment_price.csv`