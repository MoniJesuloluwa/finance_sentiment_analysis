import argparse
import os
from datetime import datetime

import pandas as pd
import yfinance as yf


def download_stock_data(ticker: str, start: str, end: str, output_path: str) -> None:
    """
    Download historical stock data for a given ticker and date range,
    then save it as a CSV to output_path.
    """
    print(f"Downloading data for {ticker} from {start} to {end}...")

    # Download using yfinance
    df = yf.download(ticker, start=start, end=end)

    if df.empty:
        print("No data returned. Check the ticker or date range.")
        return

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save to CSV
    df.to_csv(output_path)
    print(f"Saved data to {output_path}")
    print(df.head())


def parse_args():
    parser = argparse.ArgumentParser(description="Download stock price data using yfinance.")
    parser.add_argument(
        "--ticker",
        type=str,
        required=True,
        help="Stock ticker symbol, e.g. TSLA, AAPL, NVDA."
    )
    parser.add_argument(
        "--start",
        type=str,
        default="2024-01-01",
        help="Start date in YYYY-MM-DD format (default: 2024-01-01)."
    )
    parser.add_argument(
        "--end",
        type=str,
        default=datetime.today().strftime("%Y-%m-%d"),
        help="End date in YYYY-MM-DD format (default: today)."
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    # Build output file path
    output_file = os.path.join("data", "raw", f"{args.ticker}_prices.csv")

    download_stock_data(
        ticker=args.ticker,
        start=args.start,
        end=args.end,
        output_path=output_file
    )
