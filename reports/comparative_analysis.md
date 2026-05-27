# Cross-Stock Comparison: Reddit Sentiment vs Stock Price Behavior

## Overview
This project investigates how Reddit sentiment relates to stock price behavior across three high-profile equities: Tesla (TSLA), GameStop (GME), and Apple (AAPL).  
While all three stocks receive substantial attention on social media, they differ significantly in market structure, investor base, and volatility.

By applying a consistent sentiment analysis and correlation pipeline across all three assets, this study highlights how the *role* of social sentiment varies depending on the underlying market regime.

![Figure 1: Cross-stock comparison of Reddit sentiment vs stock price across TSLA, GME, and AAPL](figures/cross_stock_sentiment_comparison.png)

**Figure 1** compares the relationship between Reddit sentiment and stock price across TSLA, GME, and AAPL using scatter plots with linear regression. The figure highlights three distinct regimes: no meaningful structure for TSLA, reactive negative association for GME, and a modest positive co-movement for AAPL.

---

## Methodology Summary
For each stock:
- Reddit posts and comments mentioning the ticker were collected and cleaned.
- Text was processed using sentiment analysis to produce daily sentiment scores.
- Sentiment was aggregated by day and merged with daily closing stock prices.
- Analysis included:
  - Time-series visualization (price vs sentiment)
  - Scatter regression (same-day correlation)
  - Lagged correlation analysis (±7 days)

This standardized approach allows for direct comparison across stocks.

---

## Individual Stock Findings

### TSLA — High Attention, Low Signal
- **Same-day correlation:** r ≈ −0.02  
- **Lag structure:** None  
- **Behavior:** Sentiment fluctuates heavily but shows no consistent relationship with price.

Despite Tesla’s strong presence on Reddit, sentiment did not meaningfully correlate with daily price movements.  
Discussion activity appeared largely reactive to news and market events rather than predictive.

**Interpretation:**  
Reddit sentiment around TSLA functions primarily as background noise in an institutional and fundamentals-driven market.

---

### GME — Reactive Crowd Behavior
- **Same-day correlation:** r ≈ −0.32  
- **Strongest lagged correlation:** |r| ≈ 0.13 when sentiment lags price by ~1 day  

GME displays a clear pattern of reactive sentiment.  
Price spikes are followed by increased Reddit discussion, often accompanied by emotional or narrative-driven responses. Sentiment intensity remains elevated even as prices normalize.

**Interpretation:**  
Reddit sentiment amplifies existing price narratives but does not act as a leading indicator. This behavior is characteristic of speculative, crowd-driven markets.

---

### AAPL — Sentiment as Reflection of Fundamentals
- **Same-day correlation:** r ≈ +0.25  
- **Lagged correlations:** All |r| < 0.15, no dominant lag  

Apple exhibits a weak-to-moderate positive relationship between sentiment and price, with no clear lead–lag structure.  
Sentiment and price tend to move together over time, reflecting shared responses to earnings, product announcements, and macroeconomic conditions.

**Interpretation:**  
For mature, highly efficient stocks like AAPL, Reddit sentiment acts as a reflection of prevailing market confidence rather than a driver of price action.

---

## Comparative Summary

| Stock | Market Regime | Sentiment Role | Key Insight |
|------|---------------|----------------|-------------|
| TSLA | Institutional / Growth | Noise | High attention does not imply predictive power |
| GME | Speculative / Meme | Reaction | Sentiment follows and amplifies price moves |
| AAPL | Mature / Efficient | Reflection | Sentiment co-moves with fundamentals |

---

## Key Takeaways
1. **Social media sentiment is not universally predictive.**  
   Its relationship with price depends strongly on market structure and investor composition.

2. **Speculative environments amplify sentiment signals.**  
   In highly volatile markets (e.g., GME), sentiment reacts strongly to price but rarely leads it.

3. **Efficient markets absorb information rapidly.**  
   For mature stocks (e.g., AAPL), sentiment and price respond simultaneously to shared information sources.

4. **High visibility does not equal high signal.**  
   TSLA demonstrates that large volumes of discussion can still carry little analytical value.

---

## Conclusion
This comparative analysis shows that Reddit sentiment plays fundamentally different roles across stocks with distinct market characteristics.  
Rather than serving as a universal trading signal, sentiment should be interpreted contextually — as noise, reaction, or reflection — depending on the asset under consideration.

By combining sentiment analysis with lagged correlation and visualization techniques, this project demonstrates how social data can be rigorously evaluated rather than taken at face value.

---

## Related Analyses
- `reports/tsla_analysis.md`
- `reports/gme_analysis.md`
- `reports/aapl_analysis.md`