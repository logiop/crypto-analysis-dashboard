import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Funzione per creare il dataset
def create_crypto_dataset():
    """Crea un dataset di esempio realistico di criptovalute"""

    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')

    np.random.seed(42)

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
            daily_return = np.random.normal(0.0005, volatility)
            price = price * (1 + daily_return)
            volume = np.random.lognormal(15, 1.5)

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

# Creazione e salvataggio dataset
print("=" * 80)
print("CREAZIONE E SALVATAGGIO DATASET CRIPTOVALUTE")
print("=" * 80)

print("\n[1] Creazione dataset...")
df = create_crypto_dataset()
print(f"✓ Dataset creato: {len(df)} righe, {len(df['Cryptocurrency'].unique())} criptovalute")

# Salva il CSV
csv_path = '/Users/logio/Desktop/Data analyst/Crypto_Analysis/data/crypto_dataset.csv'
df.to_csv(csv_path, index=False)
print(f"\n[2] Dataset salvato in: {csv_path}")
print(f"✓ Dimensione file: {len(df)} righe × {len(df.columns)} colonne")

# Mostra anteprima
print("\n[3] Anteprima dati:")
print(df.head(10).to_string(index=False))

import os
print("\n[4] Statistiche:")
print(f"   - Periodo: {df['Date'].min().date()} a {df['Date'].max().date()}")
print(f"   - Criptovalute: {', '.join(df['Cryptocurrency'].unique())}")
file_size_kb = os.path.getsize(csv_path) / 1024
print(f"   - File size: {file_size_kb:.2f} KB")

print("\n" + "=" * 80)
print("✅ DATASET SALVATO CON SUCCESSO!")
print("=" * 80)
