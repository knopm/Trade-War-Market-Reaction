"""
Utilities for basic descriptive statistics and data profiling.
"""

import pandas as pd
import numpy as np

def run_comprehensive_summary_stats(df_master: pd.DataFrame, raw_tariffs: pd.DataFrame, raw_news: pd.DataFrame):
    """
    Prints out a basic summary of our main dataset variables.
    """
    
    # 1. Financial Asset Returns & Volatility
    print("\n1. Monthly Financial Asset Returns")
    
    # List of columns to check in the master file
    asset_cols = [
        "sp500", "shanghai_composite", "dxy", "usd_cny", 
        "crude_oil_wti", "steel_futures", "aluminum_futures", "soybeans"
    ]
    # Make sure we only describe columns that actually exist in the dataframe
    existing_assets = [col for col in asset_cols if col in df_master.columns]
    
    market_stats = df_master[existing_assets].describe()
    print("\nDescriptive Statistics Table:")
    print(market_stats.to_string())
    
    # Check standard deviation to see which asset fluctuated the most
    print("\nAsset Volatility (Ranked by Standard Deviation):")
    vol_ranking = df_master[existing_assets].std().sort_values(ascending=False)
    print(vol_ranking.to_string())

    # 2. Tariff Rates & Action Frequencies
    print("\n2. Tariff Rates and Frequencies")
    
    print("\nTariff Rate Percentiles:")
    # The raw file column name could vary depending on the file version, so check both
    rate_col = 'tariff_rate_pct' if 'tariff_rate_pct' in raw_tariffs.columns else 'rate'
    print(raw_tariffs[[rate_col]].describe().to_string())
    
    print("\nTariff Actions Count by Country:")
    # Calculate how many rows belong to each country to check data density distribution
    if 'country' in raw_tariffs.columns:
        country_counts = raw_tariffs['country'].value_counts()
        country_summary = pd.DataFrame({
            'Count': country_counts,
            'Share (%)': (country_counts / country_counts.sum()) * 100
        })
        print(country_summary.to_string())

    # 3. News Headline Sentiment
    print("\n3. News Headline Sentiment Distribution")
    
    # Look at the proportion of positive, neutral, and negative news mentions
    if 'sentiment' in raw_news.columns:
        sentiment_counts = raw_news['sentiment'].value_counts()
        sentiment_summary = pd.DataFrame({
            'Count': sentiment_counts,
            'Share (%)': (sentiment_counts / sentiment_counts.sum()) * 100
        })
        print(sentiment_summary.to_string())
    else:
        print("Could not find the sentiment column in the news data.")


def compute_tariff_distribution(tariffs_df: pd.DataFrame) -> pd.DataFrame:
    """
    Counts unique tariff lines and tracking margins per country.
    """
    # Select whichever column holds the numeric tariff percentage values
    rate_col = 'tariff_rate_pct' if 'tariff_rate_pct' in tariffs_df.columns else 'rate'
    
    # Aggregate data to find total announcements, average rate, and maximum rate per trading partner
    stats = tariffs_df.groupby('country').agg(
        total_announcements=(rate_col, 'count'),
        mean_tariff_rate=(rate_col, 'mean'),
        max_tariff_rate=(rate_col, 'max')
    ).reset_index()
    
    # Sort results so the most heavily targeted countries appear at the top
    return stats.sort_values(by='total_announcements', ascending=False)


def compute_market_volatility(market_df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts daily asset prices into simple log returns, filling weekend gaps.
    """
    # Ensure sequential chronology before running percentage changes
    df_sorted = market_df.sort_values('date').copy()
    financial_cols = [col for col in df_sorted.columns if col != 'date']
    
    daily_returns = pd.DataFrame(index=df_sorted.index)
    for col in financial_cols:
        # Use forward-fill to carry over Friday prices onto weekend index entries if needed
        df_sorted[col] = df_sorted[col].ffill()
        # Compute relative log changes: log(Price_t / Price_t-1)
        daily_returns[col] = np.log(df_sorted[col] / df_sorted[col].shift(1))
        
    # Isolate key baseline metrics and label the standard deviation as our volatility metric
    summary = daily_returns.describe().T[['mean', 'std', 'min', 'max']]
    summary.rename(columns={'std': 'daily_volatility'}, inplace=True)
    return summary


def compute_media_concentration(news_df: pd.DataFrame) -> pd.DataFrame:
    """
    Counts how often key trading partners show up in the news headlines.
    """
    # Convert headlines to lowercase to make the string filtering case-insensitive
    headline_text = news_df['headline'].str.lower()
    
    # Run text searches for major keywords related to targeted trade zones
    partner_metrics = {
        'China / Beijing': headline_text.str.contains('china|beijing|cny').sum(),
        'Europe / EU': headline_text.str.contains('europe|eu |brussels').sum(),
        'Mexico': headline_text.str.contains('mexic').sum(),
        'Canada': headline_text.str.contains('canad').sum(),
    }
    
    return pd.DataFrame.from_dict(partner_metrics, orient='index', columns=['Total Headlines'])