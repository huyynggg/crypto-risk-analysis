import yfinance as yf
import pandas as pd
import numpy as np

# --- Configuration ---
tickers = ['BTC-USD', 'ETH-USD', 'SOL-USD', 'ADA-USD', 'XRP-USD']
period = "1y"  # 1 Year of data

print("Fetching data from Yahoo Finance... this may take a few seconds.")

all_data = []

for ticker in tickers:
    # 1. Download data
    df = yf.download(ticker, period=period, progress=False)
    
    # 2. Reset index so 'Date' becomes a column
    df = df.reset_index()
    
    # 3. clean up columns (Yahoo sometimes returns MultiIndex)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    
    # 4. Calculate Daily Return (%)
    # Formula: (Today - Yesterday) / Yesterday
    df['Daily_Return'] = df['Close'].pct_change()
    
    # 5. Calculate Rolling Volatility (Risk)
    # We use a 30-day moving Standard Deviation.
    # Higher number = Spikier price movement (More Risk)
    df['Volatility_30D'] = df['Daily_Return'].rolling(window=30).std()
    
    # 6. Add Ticker Name (Clean up 'BTC-USD' to 'BTC')
    df['Symbol'] = ticker.split('-')[0]
    
    # 7. Select only useful columns
    df = df[['Date', 'Symbol', 'Close', 'Volume', 'Daily_Return', 'Volatility_30D']]
    
    # Remove the first 30 rows (NaN values due to rolling window)
    df = df.dropna()
    
    all_data.append(df)

# Combine all coins into one dataset
final_df = pd.concat(all_data)

# Save to CSV
filename = 'crypto_market_data.csv'
final_df.to_csv(filename, index=False)

print(f"Success! Saved {len(final_df)} rows to {filename}")
print(final_df.head())