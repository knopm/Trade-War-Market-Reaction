"""
Plotly visualization functions for the interactive dashboard.
Includes event window line charts and daily news shock bar plots.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.io as pio

# Set default renderer for Jupyter Notebook sessions
pio.renderers.default = "notebook"


# CHART 1: LINE WINDOW AROUND ALL TARIFF EVENTS
def plot_market_reaction_around_events(
    df_merged: pd.DataFrame,
    event_col: str = "tariff_rate_pct",
    title: str = "Avg Market Reaction Around Tariff Events",
    lag_range: range = range(-3, 4),
) -> None:
    """Plots the average market returns across a lead lag timeline window around tariff changes."""
    metrics = [
        "sp500", "shanghai_composite", "dxy", "usd_cny",
        "crude_oil_wti", "steel_futures", "aluminum_futures", "soybeans",
    ]

    # Filter months where a tariff update actually occurred
    event_months = df_merged[df_merged[event_col] > 0]
    
    # Calculate averages for each lag step
    window_results = {
        lag: event_months[metrics].shift(-lag).mean()
        for lag in lag_range
    }
    avg_reaction = pd.DataFrame(window_results).T

    fig = px.line(
        avg_reaction,
        labels={"index": "Months From Event", "value": "Avg Log Return", "variable": "Assets"},
        title=title,
        markers=True
    )
    fig.add_vline(x=0, line_dash="dash", line_color="red", annotation_text="Event Month")
    fig.update_layout(hovermode="x unified", template="plotly_white", xaxis=dict(tickmode="linear", dtick=1))
    fig.show()


# CHART 2: LINE WINDOW BREAKDOWN BY TARGET CATEGORY (e.g., China)
def get_available_countries(df_merged):
    """
    Finds all the country dummy columns in the dataset 
    and extracts a sorted list of names for the dropdown menu.
    """
    countries = [c.replace("country_", "") for c in df_merged.columns if c.startswith("country_")]
    return sorted(countries)

def plot_reaction_by_category(df_merged, country_name, lag_range=range(-3, 4)):
    """Plots the lead lag timeline filtered by a specific country chosen in the dropdown."""
    metrics = [
        "sp500", "shanghai_composite", "dxy", "usd_cny",
        "crude_oil_wti", "steel_futures", "aluminum_futures", "soybeans",
    ]
    
    # Map back to the generated dummy column name
    category_col = f"country_{country_name}"
    
    if category_col not in df_merged.columns:
        print(f"Column '{category_col}' not found in the master dataset.")
        return

    event_months = df_merged[df_merged[category_col] == 1]
    if event_months.empty:
        print(f"No recorded active tariff months for {country_name}.")
        return

    window_results = {lag: event_months[metrics].shift(-lag).mean() for lag in lag_range}
    avg_reaction = pd.DataFrame(window_results).T

    fig = px.line(
        avg_reaction, 
        labels={"index": "Months From Event", "value": "Avg Log Return", "variable": "Assets"},
        title=f"Market Reaction Focus: {country_name}", 
        markers=True
    )
    fig.add_vline(x=0, line_dash="dash", line_color="red", annotation_text="Event Month")
    fig.update_layout(hovermode="x unified", template="plotly_white", xaxis=dict(tickmode="linear", dtick=1))
    fig.show()


# CHART 3: US TRADE BALANCE REACTION DIFFERENTIAL
def plot_trade_balance_reaction(
    df_merged: pd.DataFrame,
    lag_range: range = range(-3, 4),
) -> None:
    """Plots trade balance adjustments comparing broad macro tariffs against China specific entries."""
    window_results = {}
    for lag in lag_range:
        # Pull shifts for general events versus country specific lines
        all_events = df_merged[df_merged["tariff_rate_pct"] > 0]["balance_pct"].shift(-lag).mean()
        china_events = df_merged[df_merged["country_China"] == 1]["balance_pct"].shift(-lag).mean()
        window_results[lag] = {"All Tariffs": all_events, "China Tariffs": china_events}

    avg_reaction = pd.DataFrame(window_results).T

    fig = px.line(
        avg_reaction,
        labels={"index": "Months From Event", "value": "Avg Balance Pct Change", "variable": "Event Type"},
        title="Trade Balance Impact Window Around Interventions",
        markers=True
    )
    fig.add_vline(x=0, line_dash="dash", line_color="red", annotation_text="Event Month")
    fig.update_layout(hovermode="x unified", template="plotly_white", xaxis=dict(tickmode="linear", dtick=1))
    fig.show()


# CHART 4: SAME-DAY HIGH FREQUENCY NEWS SHOCK EVENT (BAR CHART)
def plot_sentiment_reaction(
    df_market_raw: pd.DataFrame,
    df_news_raw: pd.DataFrame,
    sentiments: list = None,
) -> None:
    """Calculates daily log returns and plots immediate market reactions on news days."""
    if sentiments is None:
        sentiments = ["Negative", "Neutral", "Positive"]

    # Calculate daily percentage variations  from raw daily prices
    daily_returns = np.log(df_market_raw / df_market_raw.shift(1))
    
    # Generate dummy indicators from headline sentiment text tags
    df_news_dummies = pd.get_dummies(df_news_raw.set_index("date"), columns=['sentiment'], dtype=int)
    df_news_daily = df_news_dummies.groupby(level="date").max()
    
    # Inner join using matching daily calendar timestamps
    df_merged_local = df_news_daily.join(daily_returns, how="inner")
    
    metrics = [c for c in df_market_raw.columns if c in df_merged_local.columns]
    
    # Group and find the average performance based on the day's sentiment context
    analysis_df = pd.DataFrame({
        f"{s} News (t)": df_merged_local[df_merged_local[f"sentiment_{s}"] == 1][metrics].mean()
        for s in sentiments
    })

    fig = px.bar(
        analysis_df,
        barmode="group",
        labels={"index": "Assets", "value": "Avg Log Return", "variable": "Sentiment"},
        title="Same-Day High Frequency Market Response to News Sentiment (t)"
    )
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=0.8)
    fig.update_layout(template="plotly_white")
    fig.show()