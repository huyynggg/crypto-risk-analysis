# Crypto Asset Risk & Volatility Analyzer 📈

[![Tableau Public](https://img.shields.io/badge/Tableau-View_Interactive_Dashboard-E97627?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/views/CryptoAssetRiskVolatilityAnalysis/CryptoAssetRiskVolatilityAnalyzer?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

[![Dashboard Preview](volatility_analysis.png)](https://public.tableau.com/views/CryptoAssetRiskVolatilityAnalysis/CryptoAssetRiskVolatilityAnalyzer?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

## 📖 Project Overview
Investors often look at "Returns" but ignore "Risk." This project answers the question: **"Which cryptocurrency offers the best risk-adjusted return?"**

I built an automated data pipeline using Python to fetch live market data for the top 5 cryptocurrencies (BTC, ETH, SOL, ADA, XRP) and designed a Tableau dashboard to visualize volatility metrics over a 365-day rolling window.

**Key Insights:**
* **Bitcoin** demonstrated the highest Sharpe Ratio (Reward/Risk), offering stable growth with 40% less volatility than Solana.
* **Solana** provided the highest raw returns but suffered from significant drawdown periods, as visualized in the Volatility Heatmap.
* **Normalization** reveals that while price scales differ ($100 vs $90k), correlation in market movements remains high across all assets.

## 🛠️ Tools & Technologies
* **Python:** `yfinance` (API), `pandas` (Data Transformation), `numpy` (Statistical Calculations).
* **Tableau:** Level of Detail (LOD) Expressions, Dual-Axis Charting, Parameter Actions, Normalization Calculations.
* **Statistics:** Rolling Volatility (Standard Deviation), Daily Log Returns.

## 📂 Files in this Repository
| File Name | Description |
| :--- | :--- |
| `crypto_data_fetcher.py` | Python script that connects to Yahoo Finance API, calculates volatility, and cleans data. |
| `crypto_market_data.csv` | The generated dataset used for the analysis (Last 365 Days). |
| `Crypto_Risk_Analyzer.twbx` | The packaged Tableau workbook containing all visualizations and calculated fields. |

## ⚙️ How to Run the Python Script
If you want to update the data to today's date, you can run the script locally:

1. **Install dependencies:**
   ```bash
   pip install yfinance pandas numpy
