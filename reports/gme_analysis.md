# GME — Reddit Sentiment vs Stock Price Analysis  
**Period:** May 2021 – October 2021

---

## 1. Overview
This analysis examines the relationship between Reddit sentiment and GameStop’s stock price during the post-squeeze meme-stock period.  
Reddit posts and comments mentioning GME were processed using sentiment analysis and aggregated into daily sentiment scores, which were then merged with daily closing stock prices.

- **Data sources:**  
  - Reddit posts and comments (Kaggle dataset)  
  - GME historical price data (Yahoo Finance)

---

## 2. Sentiment and Price Dynamics
A dual-axis time-series visualization reveals sharp price movements early in the period, followed by sustained volatility.  
Reddit sentiment increased significantly following major price spikes and remained elevated even as prices declined.

This pattern suggests that sentiment activity was driven primarily by reaction to price action rather than anticipation of future movements.

![Figure: GME sentiment vs price over time](../data/processed/gme_sentiment_shaded.png)

---

## 3. Lagged Correlation Analysis
Lagged correlation analysis was performed to examine whether sentiment led or followed price movements.

- The strongest correlation occurred when **sentiment lagged price by approximately one day**.
- Peak correlation magnitude was approximately **|r| ≈ 0.13**.

This indicates that Reddit sentiment tended to respond to market movements rather than predict them.

![Figure: GME lagged correlation between sentiment and price](../data/processed/gme_lagged_correlation.png)

---

## 4. Correlation Analysis
A scatter plot of daily sentiment versus closing price shows a moderate negative correlation:

- **Pearson correlation:** **r ≈ −0.32**

This relationship reflects heightened sentiment following price surges and subsequent price normalization, rather than a direct causal influence of sentiment on price.

---

## 5. Interpretation
Unlike TSLA, GME exhibits clear evidence of reactive crowd behavior.  
Reddit sentiment amplified existing price narratives but did not serve as a reliable leading indicator. Instead, sentiment activity intensified following major market events and price volatility.

---

## 6. Conclusion
During the post-squeeze period, GME’s Reddit sentiment functioned primarily as a response mechanism to price movements rather than a predictive signal.  
This highlights the role of social media as an amplifier of market narratives in highly speculative environments, rather than a consistent driver of price action.

---

### Output Files
- `data/processed/gme_sentiment_shaded.png`
- `data/processed/gme_sentiment_scatter.png`
- `data/processed/gme_lagged_correlation.png`
- `data/processed/gme_sentiment_price.csv`