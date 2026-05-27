# AAPL — Reddit Sentiment vs Stock Price Analysis  
**Period:** January 2021 – October 2021

---

## 1. Overview
This analysis examines the relationship between Reddit sentiment and Apple Inc.’s stock price over a multi-month period.  
Reddit posts and comments mentioning AAPL were processed using sentiment analysis and aggregated into daily sentiment scores, which were then merged with daily closing stock prices.

- **Data sources:**  
  - Reddit posts and comments (Kaggle dataset)  
  - AAPL historical price data (Yahoo Finance)

---

## 2. Sentiment and Price Trends
A dual-axis time-series visualization shows that Apple’s stock price followed smooth, directional trends during the period, while Reddit sentiment remained relatively stable and bounded.

Sentiment fluctuations tended to align with broader price movements and notable company events, such as earnings releases and product-related discussions, rather than abrupt speculative spikes.

---

## 3. Correlation and Lag Analysis
A scatter plot with linear regression shows a weak-to-moderate positive relationship between daily sentiment and stock price.

- **Pearson correlation:** **r ≈ 0.25**

Lagged correlation analysis across ±7 days reveals no dominant leading or lagging relationship.  
All lagged correlations remain small in magnitude (|r| < 0.15), indicating that sentiment does not systematically precede or follow price movements.

---

## 4. Interpretation
Unlike speculative or hype-driven stocks, Apple’s Reddit sentiment appears to reflect broader market confidence and long-term fundamentals.  
Rather than leading price movements, sentiment co-moves with price as both respond to shared underlying information.

This behavior is consistent with a mature, widely held stock where price discovery is driven primarily by institutional activity and fundamental performance.

---

## 5. Conclusion
Reddit sentiment surrounding AAPL exhibits a stable, mildly positive association with stock price movements.  
While sentiment does not function as a predictive trading signal, it serves as a complementary indicator of prevailing market confidence and long-term narrative alignment.

---

### Output Files
- `data/processed/aapl_sentiment_shaded.png`
- `data/processed/aapl_sentiment_scatter.png`
- `data/processed/aapl_lagged_correlation.png`
- `data/processed/aapl_sentiment_price.csv`