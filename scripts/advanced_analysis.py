import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

print("=" * 80)
print("ANALISI AVANZATE - CRIPTOVALUTE")
print("=" * 80)

df = pd.read_csv('data/crypto_dataset.csv')
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date').reset_index(drop=True)

print(f"\n✓ Dataset caricato: {len(df)} righe")

# ============================================================================
# 1. INDICATORI TECNICI PER BITCOIN
# ============================================================================

print("\n" + "=" * 80)
print("1. INDICATORI TECNICI (RSI, MACD, Bollinger Bands)")
print("=" * 80)

btc = df[df['Cryptocurrency'] == 'Bitcoin'].copy()

# RSI
delta = btc['Price'].diff()
gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
rs = gain / loss
btc['RSI'] = 100 - (100 / (1 + rs))

# MACD
btc['EMA_12'] = btc['Price'].ewm(span=12, adjust=False).mean()
btc['EMA_26'] = btc['Price'].ewm(span=26, adjust=False).mean()
btc['MACD'] = btc['EMA_12'] - btc['EMA_26']
btc['Signal_Line'] = btc['MACD'].ewm(span=9, adjust=False).mean()

# Bollinger
btc['SMA_20'] = btc['Price'].rolling(window=20).mean()
btc['StdDev'] = btc['Price'].rolling(window=20).std()
btc['BBU'] = btc['SMA_20'] + (btc['StdDev'] * 2)
btc['BBL'] = btc['SMA_20'] - (btc['StdDev'] * 2)

print(f"\n🪙 Bitcoin - Indicatori Ultimi 5 Giorni:")
btc_tail = btc.tail(5)
for idx, row in btc_tail.iterrows():
    print(f"   {row['Date'].date()}: Price=${row['Price']:.0f}, RSI={row['RSI']:.1f}, MACD={row['MACD']:.4f}")

# ============================================================================
# 2. BACKTESTING STRATEGIE
# ============================================================================

print("\n" + "=" * 80)
print("2. BACKTESTING STRATEGIE DI TRADING (RSI)")
print("=" * 80)

btc_backtest = btc.copy()
btc_backtest['Position'] = 0

for i in range(1, len(btc_backtest)):
    if pd.notna(btc_backtest.iloc[i]['RSI']):
        if btc_backtest.iloc[i]['RSI'] < 30 and btc_backtest.iloc[i-1]['Position'] == 0:
            btc_backtest.iloc[i, btc_backtest.columns.get_loc('Position')] = 1
        elif btc_backtest.iloc[i]['RSI'] > 70 and btc_backtest.iloc[i-1]['Position'] == 1:
            btc_backtest.iloc[i, btc_backtest.columns.get_loc('Position')] = 0
        else:
            btc_backtest.iloc[i, btc_backtest.columns.get_loc('Position')] = btc_backtest.iloc[i-1]['Position']

btc_backtest['Daily_Return'] = btc_backtest['Price'].pct_change()
btc_backtest['Strategy_Return'] = btc_backtest['Position'].shift(1) * btc_backtest['Daily_Return']
btc_backtest['Strategy_Cum'] = (1 + btc_backtest['Strategy_Return']).cumprod()
btc_backtest['BH_Cum'] = (1 + btc_backtest['Daily_Return']).cumprod()

sr = btc_backtest['Strategy_Return'].sum() * 100
bh = btc_backtest['Daily_Return'].sum() * 100

print(f"\n📈 Bitcoin - Strategia RSI (Buy@RSI<30, Sell@RSI>70):")
print(f"   Strategy Return: {sr:.2f}%")
print(f"   Buy & Hold:      {bh:.2f}%")

backtest_all = []
for crypto in sorted(df['Cryptocurrency'].unique()):
    cr = df[df['Cryptocurrency'] == crypto]
    price_first = cr['Price'].iloc[0]
    price_last = cr['Price'].iloc[-1]
    ret = ((price_last - price_first) / price_first) * 100
    vol = cr['Price'].pct_change().std() * 100
    backtest_all.append({'Cryptocurrency': crypto, 'Return_%': round(ret, 2), 'Volatility_%': round(vol, 2)})

backtest_df = pd.DataFrame(backtest_all)
print("\n📊 PERFORMANCE TUTTI I CRYPTO:")
print(backtest_df.to_string(index=False))

# ============================================================================
# 3. VALUE AT RISK
# ============================================================================

print("\n" + "=" * 80)
print("3. VALUE AT RISK (VAR 95%)")
print("=" * 80)

print("\n⚠️  Perdita massima attesa su $10,000:")
for crypto in sorted(df['Cryptocurrency'].unique()):
    returns = df[df['Cryptocurrency'] == crypto]['Price'].pct_change() * 100
    var = returns.quantile(0.05)
    loss = 10000 * (var / 100)
    print(f"   {crypto}: VaR={var:.2f}% | Loss=${abs(loss):.0f}")

# ============================================================================
# 4. CLUSTERING
# ============================================================================

print("\n" + "=" * 80)
print("4. CLUSTERING K-MEANS")
print("=" * 80)

features = []
for crypto in sorted(df['Cryptocurrency'].unique()):
    returns = df[df['Cryptocurrency'] == crypto]['Price'].pct_change() * 100
    features.append({
        'Cryptocurrency': crypto,
        'Volatility': returns.std(),
        'Mean_Return': returns.mean(),
    })

features_df = pd.DataFrame(features)
X = StandardScaler().fit_transform(features_df[['Volatility', 'Mean_Return']])

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
features_df['Cluster'] = kmeans.fit_predict(X)

print("\n🎯 Clustering Risultati (K=3):")
for c_id in range(3):
    cryptos = features_df[features_df['Cluster'] == c_id]['Cryptocurrency'].tolist()
    vol = features_df[features_df['Cluster'] == c_id]['Volatility'].mean()
    print(f"   Cluster {c_id}: {', '.join(cryptos)} (Vol: {vol:.2f}%)")

# ============================================================================
# 5. VISUALIZZAZIONI
# ============================================================================

print("\n" + "=" * 80)
print("5. CREAZIONE VISUALIZZAZIONI")
print("=" * 80)

fig = plt.figure(figsize=(16, 12))

# Bollinger Bands
ax1 = plt.subplot(3, 3, 1)
btc_plot = btc.tail(150)
ax1.plot(btc_plot['Date'], btc_plot['Price'], linewidth=2, label='Price')
ax1.fill_between(btc_plot['Date'], btc_plot['BBL'], btc_plot['BBU'], alpha=0.2, label='Bollinger')
ax1.set_title('Bitcoin - Price & Bollinger Bands', fontweight='bold')
ax1.set_ylabel('Price ($)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# RSI
ax2 = plt.subplot(3, 3, 2)
ax2.plot(btc_plot['Date'], btc_plot['RSI'], linewidth=2, color='orange', label='RSI')
ax2.axhline(30, color='g', linestyle='--', alpha=0.5, label='Oversold')
ax2.axhline(70, color='r', linestyle='--', alpha=0.5, label='Overbought')
ax2.fill_between(btc_plot['Date'], 30, 70, alpha=0.1)
ax2.set_title('Bitcoin - RSI(14)', fontweight='bold')
ax2.set_ylabel('RSI')
ax2.set_ylim([0, 100])
ax2.legend()
ax2.grid(True, alpha=0.3)

# MACD
ax3 = plt.subplot(3, 3, 3)
ax3.plot(btc_plot['Date'], btc_plot['MACD'], label='MACD', linewidth=2)
ax3.plot(btc_plot['Date'], btc_plot['Signal_Line'], label='Signal', linewidth=2, alpha=0.7)
ax3.set_title('Bitcoin - MACD', fontweight='bold')
ax3.set_ylabel('MACD')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Backtest
ax4 = plt.subplot(3, 3, 4)
bt_plot = btc_backtest.dropna().tail(150)
x = range(len(bt_plot))
ax4.plot(x, bt_plot['Strategy_Cum'], label='Strategy', linewidth=2)
ax4.plot(x, bt_plot['BH_Cum'], label='Buy&Hold', linewidth=2, alpha=0.7)
ax4.set_title('Strategy vs Buy&Hold', fontweight='bold')
ax4.set_ylabel('Cumulative Return')
ax4.legend()
ax4.grid(True, alpha=0.3)

# Returns Dist
ax5 = plt.subplot(3, 3, 5)
for crypto in sorted(df['Cryptocurrency'].unique()):
    ret = df[df['Cryptocurrency'] == crypto]['Price'].pct_change() * 100
    ax5.hist(ret, bins=30, alpha=0.4, label=crypto)
ax5.set_title('Returns Distribution', fontweight='bold')
ax5.set_xlabel('Daily Return (%)')
ax5.legend(fontsize=8)
ax5.grid(True, alpha=0.3, axis='y')

# Clustering
ax6 = plt.subplot(3, 3, 6)
colors = ['red', 'blue', 'green']
for c_id in range(3):
    cluster_d = features_df[features_df['Cluster'] == c_id]
    ax6.scatter(cluster_d['Volatility'], cluster_d['Mean_Return'], s=200, color=colors[c_id], alpha=0.7)

for _, row in features_df.iterrows():
    ax6.annotate(row['Cryptocurrency'], (row['Volatility'], row['Mean_Return']), fontsize=9)

ax6.set_title('K-Means Clustering', fontweight='bold')
ax6.set_xlabel('Volatility (%)')
ax6.set_ylabel('Mean Return (%)')
ax6.grid(True, alpha=0.3)

# Performance
ax7 = plt.subplot(3, 3, 7)
perf = backtest_df.sort_values('Return_%')
cols = ['green' if x > 0 else 'red' for x in perf['Return_%']]
ax7.barh(perf['Cryptocurrency'], perf['Return_%'], color=cols, alpha=0.7)
ax7.set_title('Return Performance', fontweight='bold')
ax7.set_xlabel('Return (%)')
ax7.axvline(0, color='black', alpha=0.3)
ax7.grid(True, alpha=0.3, axis='x')

# Volatility
ax8 = plt.subplot(3, 3, 8)
vol_sort = backtest_df.sort_values('Volatility_%')
ax8.barh(vol_sort['Cryptocurrency'], vol_sort['Volatility_%'], color='steelblue', alpha=0.7)
ax8.set_title('Volatility Ranking', fontweight='bold')
ax8.set_xlabel('Volatility (%)')
ax8.grid(True, alpha=0.3, axis='x')

# Distribution
ax9 = plt.subplot(3, 3, 9)
btc_ret = btc['Price'].pct_change() * 100
ax9.hist(btc_ret, bins=50, color='steelblue', alpha=0.7, edgecolor='black')
ax9.axvline(btc_ret.quantile(0.05), color='red', linestyle='--', linewidth=2, label=f'VaR={btc_ret.quantile(0.05):.2f}%')
ax9.set_title('Bitcoin - Returns & VaR', fontweight='bold')
ax9.set_xlabel('Daily Return (%)')
ax9.legend()
ax9.grid(True, alpha=0.3, axis='y')

plt.suptitle('ANALISI AVANZATE - CRIPTOVALUTE', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('visualizations/advanced_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Grafici salvati: visualizations/advanced_analysis.png")
plt.close()

# Salva CSV
btc.to_csv('outputs/bitcoin_technical.csv', index=False)
backtest_df.to_csv('outputs/backtest_results.csv', index=False)
features_df.to_csv('outputs/clustering_results.csv', index=False)

print("\n" + "=" * 80)
print("✅ ANALISI AVANZATE COMPLETATE!")
print("=" * 80)
print("\nFile CSV salvati:")
print("   • outputs/bitcoin_technical.csv")
print("   • outputs/backtest_results.csv")
print("   • outputs/clustering_results.csv")
