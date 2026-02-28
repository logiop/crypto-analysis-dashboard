# 📊 Crypto Analysis Dashboard

Un'analisi completa e interattiva di criptovalute con Jupyter Notebooks, Python scripts e un dashboard Streamlit.

**Dataset:** 5 criptovalute (Bitcoin, Ethereum, Cardano, Solana, Ripple) | 731 giorni (2023-2024) | 3,655 osservazioni

---

## ✨ Features

### 📓 Jupyter Notebooks
- **Crypto_Analysis.ipynb** - Analisi esplorativa (EDA) con 13 sezioni
- **Advanced_Analysis.ipynb** - Analisi avanzate con 13 sezioni

### 🎨 Dashboard Streamlit (INTERATTIVO)
- **dashboard.py** - 7 pagine interactive con Plotly charts

### 🔧 Python Scripts
- **crypto_analysis.py** - Analisi completa EDA
- **advanced_analysis.py** - Analisi avanzate
- **save_crypto_dataset.py** - Creazione e salvataggio dataset

### 📊 Analisi Incluse

#### Indicatori Tecnici
- RSI (Relative Strength Index)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands

#### Backtesting
- Strategia RSI (Buy@<30, Sell@>70)
- Comparazione vs Buy & Hold
- Metriche di performance (Sharpe Ratio, Max Drawdown)

#### Risk Analysis
- Value at Risk (VaR) a 95% confidence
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

### Lanciare il Dashboard
```bash
cd crypto-analysis-dashboard
streamlit run dashboard.py
```

Accedi a: `http://localhost:8501`

### Aprire i Jupyter Notebooks
```bash
# EDA
jupyter lab Crypto_Analysis.ipynb

# Advanced Analysis
jupyter lab Advanced_Analysis.ipynb
```

---

## 📁 Struttura Progetto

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
- Riepilogo generale
- Rendimenti principali
- Features overview

### 📈 Overview
- Trend prezzi interattivi
- Volume di trading
- Statistiche descrittive
- Multi-select crypto e date range

### 🔧 Indicatori Tecnici
- RSI(14) con livelli oversold/overbought
- MACD con signal line
- Bollinger Bands
- Real-time metrics

### 🎯 Backtesting
- Strategia RSI vs Buy & Hold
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

### 📊 Comparazione
- Return ranking
- Volatility comparison
- Sharpe Ratio analysis
- Risk-Return profile

---

## 📈 Key Insights

✅ **Bitcoin è il più stabile** - Volatilità 2.50%
✅ **Solana ha il miglior Sharpe Ratio** - 0.19
✅ **RSI Strategy batte Buy&Hold** - +51.99% vs -13.96% per Bitcoin
✅ **VaR Analysis** - Solana più rischiosa (-8.86%)
✅ **Clustering** - 3 profili di rischio identificati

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
- Volume (Milioni)
- Market_Cap (USD)

**Time Range:** 2023-01-01 to 2024-12-31
**Rows:** 3,655
**Cryptos:** 5

---

## 🔧 Errori Corretti (v1.1)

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

Contribuzioni ben accette! Per favore:
1. Fork il progetto
2. Crea un feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit i cambiamenti (`git commit -m 'Add AmazingFeature'`)
4. Push al branch (`git push origin feature/AmazingFeature`)
5. Apri una Pull Request

---

## 📄 License

Questo progetto è under MIT License - vedi il file LICENSE per i dettagli.

---

## 👨‍💼 Author

**Giorgio Vernarecci** - [GitHub](https://github.com/logiop)

---

## 🔗 Links

- GitHub: https://github.com/logiop/crypto-analysis-dashboard
- Data Source: Kaggle Crypto Datasets

---

## 📧 Support

Per domande o issues, apri una GitHub Issue o contatta direttamente.

---

**Last Updated:** Marzo 2026
**Version:** 1.1
