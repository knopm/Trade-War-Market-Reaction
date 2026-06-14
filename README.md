# Trade War Market Reaction
Python-based analysis of market reactions to US trade war tariffs for the Data Processing in Python course at IES, Charles University.

## Repository Structure
The project separates the background analytical computation engines from the front-end user interactive reporting environment:

```
Trade-War-Market-Reaction/
├── data/
│   ├── raw/                           # Populated automatically by main.py
│   └── processed/                     # Engineered master datasets and analytics matrices
├── src/
│   ├── __init__.py
│   ├── data_load.py                   # Automated Kaggle API downloader and extraction
│   ├── exploratory.py                 # Descriptive data density and volatility profiles
│   ├── preprocess.py                  # Time-frequency master matrix engineering
│   └── visuals.py                     # Plotly visualization engine & dropdown utilities
├── summary_stats.ipynb                # Data density profiles, asset returns & volatility summary
├── visualizations.ipynb               # The final interactive visual analytics dashboard
├── main.py                            # Central pipeline orchestration execution loop
├── requirements.txt                   # Project environment dependencies
└── README.md                          # Production deployment documentation
```

## Data Sourcing & Kaggle API Requirements

The raw dataset pipeline is designed to automatically download the necessary trade and market metrics from the "US Tariff and Trade War Impact Dataset (2018–Present)" hosted on Kaggle. 

**Authentication Setup:**
Because the data collection script uses the official `kaggle` Python package to pull these files dynamically, anyone running this notebook will need their own Kaggle API credentials. 
1. Log into your Kaggle account and go to your **Account Settings**.
2. Click **Create New API Token** to download your personal `kaggle.json` credential file.
3. Place this `kaggle.json` file inside your local home directory folder.

*Note:* If the pipeline detects that the data files are already present locally inside the `data/raw/` directory, it will automatically skip the API download step and load the local files instead.

## Notebook Dashboard Overviews
**1. summary_statistics.ipynb**
Performs an in-depth empirical data density verification profile. It computes annualized market variances using relative daily log returns and calculates structural country distributions to highlight the operational bias between actual tariff policy implementations and media headline coverage frequencies.

**2. visualizations.ipynb**
Serves as your executive portfolio presentation deck. It utilizes your custom background visual engine module (`src/visuals.py`) to build responsive Plotly Lead-Lag Event Windows (±3 months) tracking net US trade deficits and pricing variations. It features an integrated `ipywidgets` dropdown allowing users to dynamically filter results by target trading partners.

## Project Proposal
* Project Name: **Analysis of Market Reactions to US Trade War Tariffs**
* Data Source: We will use the [US Tariff and Trade War Impact Dataset from Kaggle](https://www.kaggle.com/datasets/belbino/us-tariff-and-trade-war-impact-dataset-2018-present?resource=download&select=tariff_news_headlines.csv). To comply with
the course requirement for automatic data collection, we will use the Kaggle API via the kaggle
Python library to programmatically download these datasets directly into our repository. This
ensures the project is fully reproducible from scratch.
* Expected Outcomes:
  1. *Comparative Analysis*: Identification of which stock indices (from the market_reaction table) showed the highest sensitivity to changes in tariffs and news, particularly exploring the impact of negative and positive news. In addition the influence of tariffs and news about them on trade balance will be explored.
  2. *Visualizations*: Histograms and box plots, which show will show the structure of the data, namely how they are distributed, whether there are some outliers etc. Dynamic plots showing the correlation between tariff implementation dates, news and market, trade balance dips/growth.
  3. *Technical Deliverable*: A Python-based pipeline that downloads, cleans, and analyzes the data.

* Contribution:

  *Partner A*: Responsible for implementing the automated data retrieval (Kaggle API), and data preprocessing.  
  *Partner B*: Responsible for statistical analysis of index reactions, visualizations, and writing the documentation (README.md).  
  *Team Effort*: Both members will collaborate on the mandatory work-in-progress presentation and final code optimization.
