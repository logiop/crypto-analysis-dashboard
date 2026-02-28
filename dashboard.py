import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# ============================================================================
# CONFIGURAZIONE STREAMLIT
# ============================================================================

st.set_page_config(
    page_title="📊 Crypto Analysis Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Personalizzato
st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .header-title {
        color: #667eea;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# ============================================================================
# CARICAMENTO DATI
# ============================================================================

@st.cache_data
def load_data():
    df = pd.read_csv('data/crypto_dataset.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    # FIX: reset_index dopo sort_values per garantire index sequenziale
    return df.sort_values('Date').reset_index(drop=True)

df = load_data()

# ============================================================================
# SIDEBAR - NAVIGAZIONE
# ============================================================================

st.sidebar.markdown("# 📊 Dashboard Navigation")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Seleziona Pagina:",
    ["🏠 Home", "📈 Overview", "🔧 Indicatori Tecnici", "🎯 Backtesting",
     "⚠️ Risk Analysis", "🎨 Clustering", "📊 Comparazione"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 Dataset Info")
st.sidebar.metric("Periodo", f"{df['Date'].min().date()} a {df['Date'].max().date()}")
st.sidebar.metric("Criptovalute", len(df['Cryptocurrency'].unique()))
st.sidebar.metric("Osservazioni", len(df))

# ============================================================================
# PAGINA: HOME
# ============================================================================

if page == "🏠 Home":
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("<div class='header-title'>📊 Crypto Analysis Dashboard</div>", unsafe_allow_html=True)
        st.markdown("### Analisi Completa di Criptovalute (2023-2024)")

    with col2:
        st.markdown("")
        st.markdown("")
        st.write("v1.0")

    st.markdown("---")

    col1, col2, col3, col4, col5 = st.columns(5)

    cryptos = sorted(df['Cryptocurrency'].unique())

    with col1:
        btc_data = df[df['Cryptocurrency'] == 'Bitcoin']['Price']
        btc_ret = ((btc_data.iloc[-1] - btc_data.iloc[0]) / btc_data.iloc[0] * 100)
        st.metric("Bitcoin Return", f"{btc_ret:.2f}%", delta="2023-2024")

    with col2:
        eth_data = df[df['Cryptocurrency'] == 'Ethereum']['Price']
        eth_ret = ((eth_data.iloc[-1] - eth_data.iloc[0]) / eth_data.iloc[0] * 100)
        st.metric("Ethereum Return", f"{eth_ret:.2f}%", delta="2023-2024")

    with col3:
        sol_data = df[df['Cryptocurrency'] == 'Solana']['Price']
        sol_ret = ((sol_data.iloc[-1] - sol_data.iloc[0]) / sol_data.iloc[0] * 100)
        st.metric("Solana Return", f"{sol_ret:.2f}%", delta="2023-2024")

    with col4:
        ada_data = df[df['Cryptocurrency'] == 'Cardano']['Price']
        ada_ret = ((ada_data.iloc[-1] - ada_data.iloc[0]) / ada_data.iloc[0] * 100)
        st.metric("Cardano Return", f"{ada_ret:.2f}%", delta="2023-2024")

    with col5:
        xrp_data = df[df['Cryptocurrency'] == 'Ripple']['Price']
        xrp_ret = ((xrp_data.iloc[-1] - xrp_data.iloc[0]) / xrp_data.iloc[0] * 100)
        st.metric("Ripple Return", f"{xrp_ret:.2f}%", delta="2023-2024")

    st.markdown("---")

    st.markdown("### 📌 Caratteristiche Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Analisi Disponibili:**
        - 📈 Trend Prezzi e Volume
        - 🔧 Indicatori Tecnici (RSI, MACD, Bollinger)
        - 🎯 Backtesting Strategie
        - ⚠️ Value at Risk (VaR)
        - 🎨 K-Means Clustering
        - 📊 Correlazioni
        """)

    with col2:
        st.markdown("""
        **Funzionalità:**
        - 🔍 Selezione Criptovalute
        - 📅 Filtri Data
        - 💹 Metriche in Tempo Reale
        - 📊 Visualizzazioni Interattive
        - 💾 Export Dati
        """)

    st.markdown("---")

    st.info("👉 Seleziona una pagina dal menu a sinistra per iniziare l'analisi!")

# ============================================================================
# PAGINA: OVERVIEW
# ============================================================================

elif page == "📈 Overview":
    st.markdown("# 📈 Panoramica Criptovalute")

    col1, col2 = st.columns(2)

    with col1:
        selected_crypto = st.multiselect(
            "Seleziona Criptovalute:",
            sorted(df['Cryptocurrency'].unique()),
            default=sorted(df['Cryptocurrency'].unique())
        )

    with col2:
        # FIX: conversione a datetime Python nativo per compatibilità st.slider
        min_date = df['Date'].min().to_pydatetime()
        max_date = df['Date'].max().to_pydatetime()
        price_range = st.slider(
            "Seleziona Intervallo Date:",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            format="YYYY-MM-DD"
        )

    filtered_df = df[
        (df['Cryptocurrency'].isin(selected_crypto)) &
        (df['Date'] >= pd.Timestamp(price_range[0])) &
        (df['Date'] <= pd.Timestamp(price_range[1]))
    ]

    # Grafico prezzi
    fig_price = go.Figure()

    for crypto in selected_crypto:
        crypto_data = filtered_df[filtered_df['Cryptocurrency'] == crypto]
        fig_price.add_trace(go.Scatter(
            x=crypto_data['Date'],
            y=crypto_data['Price'],
            mode='lines',
            name=crypto,
            hovertemplate='<b>%{fullData.name}</b><br>Data: %{x|%Y-%m-%d}<br>Prezzo: $%{y:.2f}<extra></extra>'
        ))

    fig_price.update_layout(
        title="Trend Prezzi Criptovalute",
        xaxis_title="Data",
        yaxis_title="Prezzo (USD)",
        hovermode='x unified',
        height=500,
        template='plotly_white'
    )

    st.plotly_chart(fig_price, use_container_width=True)

    # Grafico volume
    fig_volume = go.Figure()

    for crypto in selected_crypto:
        crypto_data = filtered_df[filtered_df['Cryptocurrency'] == crypto]
        fig_volume.add_trace(go.Scatter(
            x=crypto_data['Date'],
            y=crypto_data['Volume'],
            mode='lines',
            name=crypto,
            hovertemplate='<b>%{fullData.name}</b><br>Data: %{x|%Y-%m-%d}<br>Volume: %{y:.0f}M<extra></extra>'
        ))

    fig_volume.update_layout(
        title="Volume di Trading",
        xaxis_title="Data",
        yaxis_title="Volume (Milioni)",
        hovermode='x unified',
        height=500,
        template='plotly_white'
    )

    st.plotly_chart(fig_volume, use_container_width=True)

    # Statistiche
    st.markdown("---")
    st.markdown("### 📊 Statistiche Descrittive")

    stats = []
    for crypto in selected_crypto:
        crypto_data = filtered_df[filtered_df['Cryptocurrency'] == crypto]
        if len(crypto_data) > 0:
            stats.append({
                'Crypto': crypto,
                'Min': f"${crypto_data['Price'].min():.2f}",
                'Max': f"${crypto_data['Price'].max():.2f}",
                'Media': f"${crypto_data['Price'].mean():.2f}",
                'Std': f"${crypto_data['Price'].std():.2f}"
            })

    stats_df = pd.DataFrame(stats)
    st.dataframe(stats_df, use_container_width=True)

# ============================================================================
# PAGINA: INDICATORI TECNICI
# ============================================================================

elif page == "🔧 Indicatori Tecnici":
    st.markdown("# 🔧 Indicatori Tecnici (RSI, MACD, Bollinger Bands)")

    selected_crypto = st.selectbox(
        "Seleziona Criptovaluta:",
        sorted(df['Cryptocurrency'].unique())
    )

    crypto_data = df[df['Cryptocurrency'] == selected_crypto].copy()

    # Calcola indicatori
    # RSI
    delta = crypto_data['Price'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    crypto_data['RSI'] = 100 - (100 / (1 + rs))

    # MACD
    crypto_data['EMA_12'] = crypto_data['Price'].ewm(span=12, adjust=False).mean()
    crypto_data['EMA_26'] = crypto_data['Price'].ewm(span=26, adjust=False).mean()
    crypto_data['MACD'] = crypto_data['EMA_12'] - crypto_data['EMA_26']
    crypto_data['Signal'] = crypto_data['MACD'].ewm(span=9, adjust=False).mean()

    # Bollinger Bands
    crypto_data['SMA_20'] = crypto_data['Price'].rolling(window=20).mean()
    crypto_data['StdDev'] = crypto_data['Price'].rolling(window=20).std()
    crypto_data['BBU'] = crypto_data['SMA_20'] + (crypto_data['StdDev'] * 2)
    crypto_data['BBL'] = crypto_data['SMA_20'] - (crypto_data['StdDev'] * 2)

    crypto_data = crypto_data.dropna()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("RSI (14) Ultimo", f"{crypto_data['RSI'].iloc[-1]:.1f}")

    with col2:
        st.metric("MACD Ultimo", f"{crypto_data['MACD'].iloc[-1]:.4f}")

    # RSI Chart
    fig_rsi = go.Figure()

    fig_rsi.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['RSI'],
        mode='lines',
        name='RSI(14)',
        line=dict(color='orange', width=2)
    ))

    fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)")
    fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)")

    fig_rsi.update_layout(
        title=f"{selected_crypto} - RSI(14)",
        xaxis_title="Data",
        yaxis_title="RSI",
        height=400,
        hovermode='x unified',
        template='plotly_white'
    )

    st.plotly_chart(fig_rsi, use_container_width=True)

    # MACD Chart
    fig_macd = go.Figure()

    fig_macd.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['MACD'],
        mode='lines',
        name='MACD',
        line=dict(color='blue', width=2)
    ))

    fig_macd.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['Signal'],
        mode='lines',
        name='Signal Line',
        line=dict(color='red', width=2)
    ))

    fig_macd.add_trace(go.Bar(
        x=crypto_data['Date'],
        y=crypto_data['MACD'] - crypto_data['Signal'],
        name='Histogram',
        marker=dict(color='rgba(128,128,128,0.3)')
    ))

    fig_macd.update_layout(
        title=f"{selected_crypto} - MACD",
        xaxis_title="Data",
        yaxis_title="MACD Value",
        height=400,
        hovermode='x unified',
        template='plotly_white'
    )

    st.plotly_chart(fig_macd, use_container_width=True)

    # Bollinger Bands
    fig_bb = go.Figure()

    fig_bb.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['Price'],
        mode='lines',
        name='Price',
        line=dict(color='blue', width=2)
    ))

    fig_bb.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['BBU'],
        mode='lines',
        name='Upper Band',
        line=dict(dash='dash', color='red')
    ))

    # FIX: fill='tonexty' e' corretto ma richiede che la traccia precedente (BBU)
    # sia gia' stata aggiunta. L'ordine e' BBU poi BBL con fill='tonexty' -> OK
    fig_bb.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['BBL'],
        mode='lines',
        name='Lower Band',
        line=dict(dash='dash', color='red'),
        fill='tonexty',
        fillcolor='rgba(255, 0, 0, 0.05)'
    ))

    fig_bb.update_layout(
        title=f"{selected_crypto} - Bollinger Bands",
        xaxis_title="Data",
        yaxis_title="Prezzo (USD)",
        height=400,
        hovermode='x unified',
        template='plotly_white'
    )

    st.plotly_chart(fig_bb, use_container_width=True)

# ============================================================================
# PAGINA: BACKTESTING
# ============================================================================

elif page == "🎯 Backtesting":
    st.markdown("# 🎯 Backtesting Strategia RSI")

    selected_crypto = st.selectbox(
        "Seleziona Criptovaluta per Backtest:",
        sorted(df['Cryptocurrency'].unique()),
        key="backtest_crypto"
    )

    crypto_data = df[df['Cryptocurrency'] == selected_crypto].copy().reset_index(drop=True)

    # Calcola RSI
    delta = crypto_data['Price'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    crypto_data['RSI'] = 100 - (100 / (1 + rs))

    # Strategia RSI
    crypto_data['Position'] = 0

    for i in range(1, len(crypto_data)):
        if pd.notna(crypto_data.iloc[i]['RSI']):
            if crypto_data.iloc[i]['RSI'] < 30 and crypto_data.iloc[i-1]['Position'] == 0:
                crypto_data.iloc[i, crypto_data.columns.get_loc('Position')] = 1
            elif crypto_data.iloc[i]['RSI'] > 70 and crypto_data.iloc[i-1]['Position'] == 1:
                crypto_data.iloc[i, crypto_data.columns.get_loc('Position')] = 0
            else:
                crypto_data.iloc[i, crypto_data.columns.get_loc('Position')] = crypto_data.iloc[i-1]['Position']

    crypto_data['Daily_Return'] = crypto_data['Price'].pct_change()
    crypto_data['Strategy_Return'] = crypto_data['Position'].shift(1) * crypto_data['Daily_Return']

    # FIX: fillna(0) per evitare NaN iniziale nel cumprod
    crypto_data['Strategy_Return'] = crypto_data['Strategy_Return'].fillna(0)
    crypto_data['Daily_Return'] = crypto_data['Daily_Return'].fillna(0)

    crypto_data['Strategy_Cum'] = (1 + crypto_data['Strategy_Return']).cumprod()
    crypto_data['BH_Cum'] = (1 + crypto_data['Daily_Return']).cumprod()

    # Metriche
    strategy_ret = crypto_data['Strategy_Return'].sum() * 100
    bh_ret = crypto_data['Daily_Return'].sum() * 100
    sharpe = (crypto_data['Strategy_Return'].mean() / crypto_data['Strategy_Return'].std() * np.sqrt(252)) if crypto_data['Strategy_Return'].std() > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Strategy Return", f"{strategy_ret:.2f}%", delta=f"{strategy_ret-bh_ret:.2f}%")

    with col2:
        st.metric("Buy & Hold", f"{bh_ret:.2f}%")

    with col3:
        st.metric("Sharpe Ratio", f"{sharpe:.2f}")

    with col4:
        st.metric("Outperformance", f"{strategy_ret-bh_ret:.2f}%", delta="vs B&H")

    st.markdown("---")

    # Grafico backtest
    fig_backtest = go.Figure()

    fig_backtest.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['Strategy_Cum'],
        mode='lines',
        name='RSI Strategy',
        line=dict(color='blue', width=2)
    ))

    fig_backtest.add_trace(go.Scatter(
        x=crypto_data['Date'],
        y=crypto_data['BH_Cum'],
        mode='lines',
        name='Buy & Hold',
        line=dict(color='orange', width=2, dash='dash')
    ))

    fig_backtest.update_layout(
        title=f"{selected_crypto} - Strategy vs Buy & Hold",
        xaxis_title="Data",
        yaxis_title="Cumulative Return",
        height=500,
        hovermode='x unified',
        template='plotly_white'
    )

    st.plotly_chart(fig_backtest, use_container_width=True)

# ============================================================================
# PAGINA: RISK ANALYSIS
# ============================================================================

elif page == "⚠️ Risk Analysis":
    st.markdown("# ⚠️ Value at Risk (VaR) Analysis")

    col1, col2 = st.columns(2)

    with col1:
        selected_cryptos_var = st.multiselect(
            "Seleziona Criptovalute:",
            sorted(df['Cryptocurrency'].unique()),
            default=sorted(df['Cryptocurrency'].unique()),
            key="var_cryptos"
        )

    with col2:
        confidence = st.select_slider(
            "Confidence Level:",
            options=[90, 95, 99],
            value=95
        )

    # Calcola VaR
    var_results = []
    for crypto in selected_cryptos_var:
        returns = df[df['Cryptocurrency'] == crypto]['Price'].pct_change() * 100
        var_level = (100 - confidence) / 100
        var = returns.quantile(var_level)
        cvar = returns[returns <= var].mean()

        var_results.append({
            'Crypto': crypto,
            'VaR_%': var,
            'CVaR_%': cvar,
            'VaR_$': 10000 * (var / 100),
            'Volatility': returns.std()
        })

    var_df = pd.DataFrame(var_results)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### VaR Ranking")
        var_ranked = var_df.sort_values('VaR_%')

        fig_var = go.Figure()
        fig_var.add_trace(go.Bar(
            x=var_ranked['VaR_%'],
            y=var_ranked['Crypto'],
            orientation='h',
            marker=dict(color='darkred', opacity=0.7)
        ))

        fig_var.update_layout(
            title=f"VaR ({confidence}% Confidence)",
            xaxis_title="VaR (%)",
            height=400,
            template='plotly_white'
        )

        st.plotly_chart(fig_var, use_container_width=True)

    with col2:
        st.markdown("### Loss in Dollari (su $10,000)")

        fig_loss = go.Figure()
        fig_loss.add_trace(go.Bar(
            x=abs(var_ranked['VaR_$']),
            y=var_ranked['Crypto'],
            orientation='h',
            marker=dict(color='red', opacity=0.7)
        ))

        fig_loss.update_layout(
            title="Perdita Massima (VaR)",
            xaxis_title="Loss ($)",
            height=400,
            template='plotly_white'
        )

        st.plotly_chart(fig_loss, use_container_width=True)

    st.markdown("---")
    st.markdown("### Dettagli VaR")

    st.dataframe(var_df.round(2), use_container_width=True)

# ============================================================================
# PAGINA: CLUSTERING
# ============================================================================

elif page == "🎨 Clustering":
    st.markdown("# 🎨 K-Means Clustering")

    clustering_features = []
    for crypto in sorted(df['Cryptocurrency'].unique()):
        returns = df[df['Cryptocurrency'] == crypto]['Price'].pct_change() * 100

        clustering_features.append({
            'Crypto': crypto,
            'Volatility': returns.std(),
            'Mean_Return': returns.mean(),
            'Skewness': returns.skew(),
            'Kurtosis': returns.kurtosis()
        })

    cluster_df = pd.DataFrame(clustering_features)

    # K-Means
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(cluster_df[['Volatility', 'Mean_Return', 'Skewness', 'Kurtosis']])

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    cluster_df['Cluster'] = kmeans.fit_predict(X_scaled)

    # FIX 1: Converte Cluster in stringa affinche' color_discrete_sequence venga rispettato
    cluster_df['Cluster'] = cluster_df['Cluster'].astype(str)

    # FIX 2: Kurtosis puo' essere negativo -> Plotly non accetta size negativa
    # Usa abs(Kurtosis) + offset minimo per garantire valori positivi
    cluster_df['Kurtosis_size'] = cluster_df['Kurtosis'].abs() + 0.1

    # Visualizzazione
    fig_cluster = px.scatter(
        cluster_df,
        x='Volatility',
        y='Mean_Return',
        color='Cluster',
        size='Kurtosis_size',
        hover_name='Crypto',
        hover_data={'Kurtosis_size': False, 'Kurtosis': ':.4f'},
        title='K-Means Clustering (Volatility vs Return)',
        labels={'Volatility': 'Volatility (%)', 'Mean_Return': 'Mean Return (%)'},
        color_discrete_sequence=['red', 'blue', 'green']
    )

    # FIX 3: Non sovrascrivere size con un valore fisso dopo aver usato size=colonna
    fig_cluster.update_traces(marker=dict(opacity=0.7, line=dict(width=2)))
    fig_cluster.update_layout(height=500, template='plotly_white')

    st.plotly_chart(fig_cluster, use_container_width=True)

    st.markdown("---")
    st.markdown("### Cluster Composition")

    for cluster_id in range(3):
        cluster_cryptos = cluster_df[cluster_df['Cluster'] == str(cluster_id)]['Crypto'].tolist()
        st.info(f"**Cluster {cluster_id}:** {', '.join(cluster_cryptos)}")

# ============================================================================
# PAGINA: COMPARAZIONE
# ============================================================================

elif page == "📊 Comparazione":
    st.markdown("# 📊 Comparazione Criptovalute")

    selected_cryptos_comp = st.multiselect(
        "Seleziona Criptovalute da Confrontare:",
        sorted(df['Cryptocurrency'].unique()),
        default=sorted(df['Cryptocurrency'].unique()),
        key="comp_cryptos"
    )

    comp_results = []
    for crypto in selected_cryptos_comp:
        crypto_data = df[df['Cryptocurrency'] == crypto]

        price_start = crypto_data['Price'].iloc[0]
        price_end = crypto_data['Price'].iloc[-1]
        total_return = ((price_end - price_start) / price_start) * 100

        daily_returns = crypto_data['Price'].pct_change() * 100
        volatility = daily_returns.std()
        sharpe = (daily_returns.mean() / volatility * np.sqrt(252)) if volatility > 0 else 0

        comp_results.append({
            'Crypto': crypto,
            'Return_%': total_return,
            'Volatility_%': volatility,
            'Sharpe_Ratio': sharpe,
            'Final_Price': price_end
        })

    comp_df = pd.DataFrame(comp_results)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Return Comparison")
        fig_return = px.bar(
            comp_df.sort_values('Return_%'),
            x='Return_%',
            y='Crypto',
            orientation='h',
            color='Return_%',
            color_continuous_scale='RdYlGn',
            title='Total Return (2023-2024)'
        )
        fig_return.update_layout(height=400, template='plotly_white')
        st.plotly_chart(fig_return, use_container_width=True)

    with col2:
        st.markdown("### Volatility Comparison")
        fig_vol = px.bar(
            comp_df.sort_values('Volatility_%'),
            x='Volatility_%',
            y='Crypto',
            orientation='h',
            title='Volatility (%)',
            color_discrete_sequence=['steelblue']
        )
        fig_vol.update_layout(height=400, template='plotly_white')
        st.plotly_chart(fig_vol, use_container_width=True)

    st.markdown("---")
    st.markdown("### Risk-Return Scatter")

    # FIX: Sharpe_Ratio puo' essere negativo -> Plotly non accetta size negativa
    # Usa abs(Sharpe_Ratio) + offset per garantire valori positivi
    comp_df['Sharpe_size'] = comp_df['Sharpe_Ratio'].abs() + 0.1

    fig_scatter = px.scatter(
        comp_df,
        x='Volatility_%',
        y='Return_%',
        size='Sharpe_size',
        hover_name='Crypto',
        hover_data={'Sharpe_size': False, 'Sharpe_Ratio': ':.3f'},
        title='Risk-Return Profile',
        labels={'Volatility_%': 'Volatility (%)', 'Return_%': 'Return (%)'}
    )

    fig_scatter.update_traces(marker=dict(opacity=0.7))
    fig_scatter.update_layout(height=500, template='plotly_white')
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("---")
    st.markdown("### Metriche Dettagliate")
    st.dataframe(comp_df.drop(columns=['Sharpe_size']).round(2), use_container_width=True)

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; font-size: 0.9em;'>
    <p>📊 Crypto Analysis Dashboard v1.0 | Dati: 2023-2024</p>
    <p>Creato con Streamlit e Plotly</p>
</div>
""", unsafe_allow_html=True)
