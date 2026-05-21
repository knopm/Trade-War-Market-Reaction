# Trade War Market Reaction
Python-based analysis of market reactions to US trade war tariffs for the Data Processing in Python course at IES, Charles University.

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
