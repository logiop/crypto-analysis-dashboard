import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Impostazioni per i grafici
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# ============================================================================
# 1. CREAZIONE DATASET DI ESEMPIO
# ============================================================================

def create_crypto_dataset():
    """Crea un dataset di esempio realistico di criptovalute"""

    # Data inizio e fine
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')

    np.random.seed(42)

    # Creiamo dati per 5 criptovalute
    cryptocurrencies = {
        'Bitcoin': {'initial_price': 16500, 'volatility': 0.025},
        'Ethereum': {'initial_price': 1200, 'volatility': 0.035},
        'Cardano': {'initial_price': 0.50, 'volatility': 0.045},
        'Solana': {'initial_price': 25, 'volatility': 0.055},
        'Ripple': {'initial_price': 0.65, 'volatility': 0.040}
    }

    data = []

    for crypto_name, params in cryptocurrencies.items():
        price = params['initial_price']
        volatility = params['volatility']

        for date in date_range:
            # Random walk con drift positivo
            daily_return = np.random.normal(0.0005, volatility)
            price = price * (1 + daily_return)

            volume = np.random.lognormal(15, 1.5)  # Volume in milioni

            data.append({
                'Date': date,
                'Cryptocurrency': crypto_name,
                'Price': round(price, 8),
                'Volume': round(volume, 2),
                'Market_Cap': round(price * volume * np.random.uniform(0.8, 1.2), 2)
            })

    df = pd.DataFrame(data)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(['Cryptocurrency', 'Date']).reset_index(drop=True)

    return df

# Creazione dataset
print("=" * 80)
print("ANALISI DATASET CRIPTOVALUTE")
print("=" * 80)
print("\n[1] Creazione dataset di esempio...")
df = create_crypto_dataset()
print(f"✓ Dataset creato: {len(df)} righe, {len(df['Cryptocurrency'].unique())} criptovalute")
print(f"✓ Periodo: {df['Date'].min().date()} a {df['Date'].max().date()}")

# ============================================================================
# 2. ANALISI ESPLORATIVA (EDA)
# ============================================================================

print("\n" + "=" * 80)
print("2. ANALISI ESPLORATIVA DEI DATI")
print("=" * 80)

print("\n📊 Primissime righe del dataset:")
print(df.head(10))

print("\n📋 Informazioni sul dataset:")
print(f"Shape: {df.shape}")
print(f"\nCriptovalute nel dataset: {df['Cryptocurrency'].unique().tolist()}")
print(f"\nTipi di dati:\n{df.dtypes}")
print(f"\nValori mancanti:\n{df.isnull().sum()}")

# ============================================================================
# 3. STATISTICHE DESCRITTIVE
# ============================================================================

print("\n" + "=" * 80)
print("3. STATISTICHE DESCRITTIVE PER CRIPTOVALUTA")
print("=" * 80)

for crypto in df['Cryptocurrency'].unique():
    crypto_data = df[df['Cryptocurrency'] == crypto]['Price']
    print(f"\n🪙 {crypto}:")
    print(f"   Prezzo Minimo:     ${crypto_data.min():,.2f}")
    print(f"   Prezzo Massimo:    ${crypto_data.max():,.2f}")
    print(f"   Prezzo Medio:      ${crypto_data.mean():,.2f}")
    print(f"   Deviazione Std:    ${crypto_data.std():,.2f}")
    print(f"   Variazione:        {((crypto_data.iloc[-1] - crypto_data.iloc[0]) / crypto_data.iloc[0] * 100):+.2f}%")

# ============================================================================
# 4. CALCOLO METRICHE AGGIUNTIVE
# ============================================================================

print("\n" + "=" * 80)
print("4. METRICHE DI PERFORMANCE")
print("=" * 80)

# Calcoliamo rendimento giornaliero e volatilità
df['Daily_Return'] = df.groupby('Cryptocurrency')['Price'].pct_change() * 100

# Calcolo volatilità 7 giorni e media mobile
df['Volatility_7d'] = df.groupby('Cryptocurrency')['Daily_Return'].transform(lambda x: x.rolling(7).std())
df['MA_30'] = df.groupby('Cryptocurrency')['Price'].transform(lambda x: x.rolling(30).mean())

performance = []
for crypto in df['Cryptocurrency'].unique():
    crypto_data = df[df['Cryptocurrency'] == crypto].copy()

    rendimento_totale = ((crypto_data['Price'].iloc[-1] - crypto_data['Price'].iloc[0]) / crypto_data['Price'].iloc[0]) * 100
    volatilita_media = crypto_data['Daily_Return'].std()
    sharpe_ratio = (crypto_data['Daily_Return'].mean() / crypto_data['Daily_Return'].std()) * np.sqrt(252) if crypto_data['Daily_Return'].std() != 0 else 0
    volume_medio = crypto_data['Volume'].mean()

    performance.append({
        'Cryptocurrency': crypto,
        'Rendimento_Totale_%': round(rendimento_totale, 2),
        'Volatilita_Media_%': round(volatilita_media, 2),
        'Sharpe_Ratio': round(sharpe_ratio, 2),
        'Volume_Medio_M': round(volume_medio, 2)
    })

performance_df = pd.DataFrame(performance).sort_values('Rendimento_Totale_%', ascending=False)
print("\n" + performance_df.to_string(index=False))

# ============================================================================
# 5. CORRELAZIONI
# ============================================================================

print("\n" + "=" * 80)
print("5. MATRICE DI CORRELAZIONE TRA CRIPTOVALUTE")
print("=" * 80)

pivot_prices = df.pivot(index='Date', columns='Cryptocurrency', values='Price')
correlation_matrix = pivot_prices.corr()
print("\n" + correlation_matrix.to_string())

# ============================================================================
# 6. VISUALIZZAZIONI
# ============================================================================

print("\n" + "=" * 80)
print("6. CREAZIONE VISUALIZZAZIONI")
print("=" * 80)

fig = plt.figure(figsize=(16, 12))

# Plot 1: Trend prezzi nel tempo
ax1 = plt.subplot(3, 2, 1)
for crypto in df['Cryptocurrency'].unique():
    crypto_data = df[df['Cryptocurrency'] == crypto]
    ax1.plot(crypto_data['Date'], crypto_data['Price'], label=crypto, linewidth=2, alpha=0.8)
ax1.set_title('Trend Prezzi Criptovalute (2023-2024)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Data')
ax1.set_ylabel('Prezzo ($)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Plot 2: Volume di trading
ax2 = plt.subplot(3, 2, 2)
for crypto in df['Cryptocurrency'].unique():
    crypto_data = df[df['Cryptocurrency'] == crypto]
    ax2.plot(crypto_data['Date'], crypto_data['Volume'], label=crypto, linewidth=2, alpha=0.8)
ax2.set_title('Volume di Trading nel Tempo', fontsize=12, fontweight='bold')
ax2.set_xlabel('Data')
ax2.set_ylabel('Volume (Milioni)')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Plot 3: Distribuzione rendimenti giornalieri
ax3 = plt.subplot(3, 2, 3)
for crypto in df['Cryptocurrency'].unique():
    crypto_data = df[df['Cryptocurrency'] == crypto]['Daily_Return'].dropna()
    ax3.hist(crypto_data, alpha=0.5, label=crypto, bins=30)
ax3.set_title('Distribuzione Rendimenti Giornalieri', fontsize=12, fontweight='bold')
ax3.set_xlabel('Rendimento Giornaliero (%)')
ax3.set_ylabel('Frequenza')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Plot 4: Heatmap correlazioni
ax4 = plt.subplot(3, 2, 4)
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            cbar_kws={'label': 'Correlazione'}, ax=ax4, vmin=-1, vmax=1)
ax4.set_title('Matrice di Correlazione', fontsize=12, fontweight='bold')

# Plot 5: Performance comparativa
ax5 = plt.subplot(3, 2, 5)
colors = plt.cm.viridis(np.linspace(0, 1, len(performance_df)))
bars = ax5.bar(performance_df['Cryptocurrency'], performance_df['Rendimento_Totale_%'], color=colors)
ax5.set_title('Rendimento Totale per Criptovaluta', fontsize=12, fontweight='bold')
ax5.set_ylabel('Rendimento (%)')
ax5.axhline(y=0, color='red', linestyle='--', alpha=0.5)
ax5.grid(True, alpha=0.3, axis='y')
# Aggiungi valori sui bar
for bar in bars:
    height = bar.get_height()
    ax5.text(bar.get_x() + bar.get_width()/2., height,
            f'{height:.1f}%', ha='center', va='bottom' if height > 0 else 'top')

# Plot 6: Volatilità per criptovaluta
ax6 = plt.subplot(3, 2, 6)
volatility_data = []
for crypto in df['Cryptocurrency'].unique():
    crypto_vol = df[df['Cryptocurrency'] == crypto]['Daily_Return'].std()
    volatility_data.append({'Cryptocurrency': crypto, 'Volatility': crypto_vol})
vol_df = pd.DataFrame(volatility_data).sort_values('Volatility', ascending=True)
colors = plt.cm.RdYlGn_r(np.linspace(0.3, 0.7, len(vol_df)))
ax6.barh(vol_df['Cryptocurrency'], vol_df['Volatility'], color=colors)
ax6.set_title('Volatilità Media (Deviazione Std Rendimenti)', fontsize=12, fontweight='bold')
ax6.set_xlabel('Volatilità (%)')
ax6.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('/Users/logio/crypto_analysis.png', dpi=300, bbox_inches='tight')
print("\n✓ Grafici salvati come 'crypto_analysis.png'")
plt.close()

# ============================================================================
# 7. ANALISI AVANZATA
# ============================================================================

print("\n" + "=" * 80)
print("7. ANALISI AVANZATA")
print("=" * 80)

# Periodi di massima volatilità
print("\n📈 Periodi di Massima Volatilità (ultimi 30 giorni):")
recent_data = df[df['Date'] >= df['Date'].max() - timedelta(days=30)]
for crypto in recent_data['Cryptocurrency'].unique():
    crypto_recent = recent_data[recent_data['Cryptocurrency'] == crypto]['Daily_Return'].dropna()
    if len(crypto_recent) > 0:
        print(f"   {crypto}: {crypto_recent.std():.2f}%")

# Criptovaluta con migliore rapporto rischio-rendimento
print("\n🏆 Rapporto Sharpe Ratio (migliore rischio-rendimento):")
print(performance_df[['Cryptocurrency', 'Sharpe_Ratio']].sort_values('Sharpe_Ratio', ascending=False).to_string(index=False))

# Correlazioni significative
print("\n🔗 Correlazioni più Significative:")
corr_pairs = []
for i in range(len(correlation_matrix.columns)):
    for j in range(i+1, len(correlation_matrix.columns)):
        corr_value = correlation_matrix.iloc[i, j]
        corr_pairs.append({
            'Pair': f"{correlation_matrix.columns[i]} - {correlation_matrix.columns[j]}",
            'Correlazione': round(corr_value, 3)
        })
corr_df = pd.DataFrame(corr_pairs).sort_values('Correlazione', ascending=False)
print(corr_df.to_string(index=False))

print("\n" + "=" * 80)
print("✅ ANALISI COMPLETATA!")
print("=" * 80)
