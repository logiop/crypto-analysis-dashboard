# 📊 Crypto Analysis Dashboard

A comprehensive and interactive analysis of cryptocurrencies with Jupyter Notebooks, Python scripts, and a Streamlit dashboard.

**Dataset:** 5 cryptocurrencies (Bitcoin, Ethereum, Cardano, Solana, Ripple) | 731 days (2023-2024) | 3,655 observations

---

## ✨ Features

### 📓 Jupyter Notebooks
- **Crypto_Analysis.ipynb** - Exploratory Data Analysis (EDA) with 13 sections
- **Advanced_Analysis.ipynb** - Advanced analysis with 13 sections

### 🎨 Streamlit Dashboard (INTERACTIVE)
- **dashboard.py** - 7 interactive pages with Plotly charts

### 🔧 Python Scripts
- **crypto_analysis.py** - Complete EDA analysis
- **advanced_analysis.py** - Advanced analysis
- **save_crypto_dataset.py** - Dataset creation and saving

### 📊 Included Analysis

#### Technical Indicators
- RSI (Relative Strength Index)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands

#### Backtesting
- RSI Trading Strategy (Buy@<30, Sell@>70)
- Performance comparison vs Buy & Hold
- Performance metrics (Sharpe Ratio, Max Drawdown)

#### Risk Analysis
- Value at Risk (VaR) at 95% confidence
- Expected Shortfall (CVaR)
- Volatility analysis

#### Clustering
- K-Means (K=3)
- Risk-Return profiling
- Feature analysis

---

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn plotly
pip install scikit-learn jupyter streamlit
```

### Run the Dashboard
```bash
cd crypto-analysis-dashboard
streamlit run dashboard.py
```

Access at: `http://localhost:8501`

### Open Jupyter Notebooks
```bash
# EDA
jupyter lab Crypto_Analysis.ipynb

# Advanced Analysis
jupyter lab Advanced_Analysis.ipynb
```

---

## 📁 Project Structure

```
crypto-analysis-dashboard/
├── 📓 Crypto_Analysis.ipynb              # EDA Notebook
├── 📓 Advanced_Analysis.ipynb            # Advanced Analysis Notebook
├── 🎨 dashboard.py                       # Streamlit Dashboard
├── 📄 README.md                          # This file
├── data/
│   └── crypto_dataset.csv                # Dataset (3,655 rows)
├── scripts/
│   ├── crypto_analysis.py
│   ├── save_crypto_dataset.py
│   └── advanced_analysis.py
├── outputs/
│   ├── bitcoin_technical.csv
│   ├── backtest_results.csv
│   └── clustering_results.csv
└── visualizations/
    ├── crypto_analysis.png
    └── advanced_analysis.png
```

---

## 📊 Dashboard Pages

### 🏠 Home
- General overview
- Main returns
- Features overview

### 📈 Overview
- Interactive price trends
- Trading volume
- Descriptive statistics
- Multi-select crypto and date range

### 🔧 Technical Indicators
- RSI(14) with oversold/overbought levels
- MACD with signal line
- Bollinger Bands
- Real-time metrics

### 🎯 Backtesting
- RSI Strategy vs Buy & Hold
- Cumulative returns chart
- Drawdown analysis
- Performance metrics

### ⚠️ Risk Analysis
- Value at Risk (95%, 90%, 99%)
- Expected Shortfall
- Loss visualization
- Volatility ranking

### 🎨 Clustering
- K-Means clustering visualization
- Risk-Return scatter
- Cluster composition
- Feature analysis

### 📊 Comparison
- Return ranking
- Volatility comparison
- Sharpe Ratio analysis
- Risk-Return profile

---

## 📈 Key Insights

✅ **Bitcoin is Most Stable** - Volatility 2.50%
✅ **Solana Best Risk-Adjusted Returns** - Sharpe Ratio 0.19
✅ **RSI Strategy Outperforms Buy&Hold** - +51.99% vs -13.96% for Bitcoin
✅ **VaR Analysis** - Solana Highest Risk (-8.86%)
✅ **Clustering** - 3 Risk Profiles Identified

---

## 🛠️ Technologies Used

- **Python 3.9+**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Matplotlib/Seaborn** - Static visualizations
- **Plotly** - Interactive charts
- **Scikit-learn** - ML clustering
- **Jupyter** - Interactive notebooks
- **Streamlit** - Web dashboard

---

## 📊 Dataset

**File:** `data/crypto_dataset.csv`

**Columns:**
- Date (YYYY-MM-DD)
- Cryptocurrency (Bitcoin, Ethereum, Cardano, Solana, Ripple)
- Price (USD)
- Volume (Millions)
- Market_Cap (USD)

**Time Range:** 2023-01-01 to 2024-12-31
**Rows:** 3,655
**Cryptos:** 5

---

## 🔧 Bug Fixes (v1.1)

✅ Fixed Plotly size parameter with negative values
✅ Fixed Streamlit slider with timestamp objects
✅ Fixed DataFrame indexing in backtesting
✅ Fixed cluster color mapping (int to string)
✅ Fixed NaN propagation in cumulative returns
✅ Optimized performance with caching

---

## 📝 Usage Examples

### Run EDA Analysis
```bash
python scripts/crypto_analysis.py
```

### Run Advanced Analysis
```bash
python scripts/advanced_analysis.py
```

### Generate Dataset
```bash
python scripts/save_crypto_dataset.py
```

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is under MIT License - see the LICENSE file for details.

---

## 👨‍💼 Author

**Giorgio Vernarecci** - [GitHub](https://github.com/logiop)

---

## 🔗 Links

- GitHub: https://github.com/logiop/crypto-analysis-dashboard
- Data Source: Kaggle Crypto Datasets

---

## 📧 Support

For questions or issues, please open a GitHub Issue or contact directly.

---

**Last Updated:** March 2026
**Version:** 1.1
