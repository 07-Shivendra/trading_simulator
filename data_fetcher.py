import yfinance as yf
import pandas as pd

def fetch_data(ticker, start_date, end_date, output_file):
    print(f"Fetching {ticker} data from {start_date} to {end_date}...")
    
    stock = yf.Ticker(ticker)
    data = stock.history(start=start_date, end=end_date)
    data.reset_index(inplace=True)
    data.to_csv(output_file, index=False)
    
    print(f"Success! Data saved to {output_file}")

if __name__ == "__main__":
    fetch_data("AAPL", "2023-01-01", "2024-01-01", "market_data.csv")