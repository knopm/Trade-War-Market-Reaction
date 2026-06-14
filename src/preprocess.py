"""
Data cleaning and preprocessing pipeline.
Aligns daily financial assets and news with monthly macroeconomic variables.
"""

import pandas as pd
import numpy as np
from pathlib import Path

def load_and_clean_market(data_path: Path) -> pd.DataFrame:
    """Loads daily market data, downsamples to monthly, and calculates log returns."""
    df = pd.read_csv(data_path / "market_reaction.csv")
    df['date'] = pd.to_datetime(df['date'])
    
    # Grab the closing or last available price for each month
    monthly_prices = df.groupby(pd.Grouper(key='date', freq='ME')).last()
    
    # Use log returns for relative month-over-month performance changes
    monthly_log_returns = np.log(monthly_prices / monthly_prices.shift(1))
    monthly_log_returns.dropna(inplace=True)
    
    return monthly_log_returns


def load_and_clean_trade(data_path: Path) -> pd.DataFrame:
    """Loads monthly trade balance and calculates percentage changes."""
    df_trade = pd.read_csv(data_path / "trade_balance.csv")
    df_trade['date'] = pd.to_datetime(df_trade['date'])
    df_trade.set_index('date', inplace=True)
    
    # Calculate simple percentage shifts in the deficit or balance
    df_trade['balance_pct'] = df_trade['us_trade_balance_bn'].pct_change()
    df_trade.dropna(inplace=True)
    
    # Resample to make sure the month-end dates align exactly with other metrics
    return df_trade[['balance_pct']].resample('ME').last()


def load_and_clean_tariffs(data_path: Path) -> pd.DataFrame:
    """Cleans raw tariff logs, creates dummy flags, and rolls them up to monthly records."""
    df_tariffs = pd.read_csv(data_path / "tariff_rates.csv")
    
    # Drop the trailing metadata columns that we don't need
    df_tariffs = df_tariffs.iloc[:, :-3]
    
    # Standardize categorizations
    df_tariffs['product_category'] = df_tariffs['product_category'].replace('All Goods', 'General')
    df_tariffs['date'] = pd.to_datetime(df_tariffs['date'])
    df_tariffs.set_index('date', inplace=True)
    
    # Turn text strings into 0 or 1 indicator variables
    df_tariffs = pd.get_dummies(df_tariffs, columns=['country', 'product_category'], dtype=int)
    
    # Aggregate daily rows to monthly intervals
    # Take the average rate for the numeric column, but use 'max' to preserve dummy triggers (1)
    df_tariffs_monthly = df_tariffs.resample('ME').agg(
        {col: 'mean' if col == 'tariff_rate_pct' else 'max' for col in df_tariffs.columns}
    )
    
    return df_tariffs_monthly


def load_and_clean_news(data_path: Path) -> pd.DataFrame:
    """Isolates sentiment labels in news data and returns monthly dummy indicators."""
    df_news = pd.read_csv(data_path / "tariff_news_headlines.csv")
    df_news = df_news[['date', 'sentiment']]
    df_news['date'] = pd.to_datetime(df_news['date'])
    df_news.set_index('date', inplace=True)
    
    df_news = pd.get_dummies(df_news, columns=['sentiment'], dtype=int)
    
    # Flag whether a specific sentiment type occurred at least once during that month
    df_news_monthly = df_news.resample('ME').max()
    
    return df_news_monthly


def run_preprocessing_pipeline(raw_dir="data/raw", processed_dir="data/processed"):
    """
    Combines all individual cleaning functions, joins the datasets,
    and exports a final unified table for our visualizations.
    """
    raw_path = Path(raw_dir)
    processed_path = Path(processed_dir)
    
    print("Processing market records...")
    market_df = load_and_clean_market(raw_path)
    
    print("Processing trade statistics...")
    trade_df = load_and_clean_trade(raw_path)
    
    print("Processing tariff tracking data...")
    tariff_df = load_and_clean_tariffs(raw_path)
    
    print("Processing news sentiment data...")
    news_df = load_and_clean_news(raw_path)
    
    print("Merging data into a single master file...")
    # Left-join everything onto the financial asset month-end baseline timeline
    master_df = market_df \
        .join(tariff_df, how='left') \
        .join(news_df, how='left') \
        .join(trade_df, how='left') \
        .fillna(0)  # Fill missing entries with 0 (e.g., months with no tariff adjustments)
        
    # Create directory if missing and save the master file
    processed_path.mkdir(parents=True, exist_ok=True)
    output_file = processed_path / "master_dataset.csv"
    master_df.to_csv(output_file)
    
    print(f"Master file saved to: {output_file}")
    return master_df