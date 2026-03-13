import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from Agent.data_agent import DataAgent
from Agent.prediction_model import PredictionModel
from Agent.reasoning_engine import ReasoningEngine
from Agent.sentiment_agent import SentimentAgent

# Page Config
st.set_page_config(
    page_title="BullsEye AI - Finansal Analiz Ajanı",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# SEO Meta Tags
st.markdown("""
    <head>
        <meta name="description" content="BullsEye AI - Monte Carlo simülasyonu ve yapay zeka destekli yatırım stratejisti ile profesyonel finansal analiz terminali.">
        <meta property="og:title" content="BullsEye AI - Finansal Analiz Ajanı">
        <meta property="og:description" content="Yatırım kararlarınızı rakamlarla ve bilimsel modellerle güçlendirin.">
        <meta property="og:type" content="website">
    </head>
""", unsafe_allow_html=True)

# Custom CSS for Dark Mode Aesthetic & Hiding Streamlit Elements
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1f2937 !important;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #374151;
        color: white !important;
    }
    /* Target labels and values specifically for Streamlit light mode override */
    [data-testid="stMetricLabel"] > div {
        color: #9ca3af !important; /* Silver for labels */
    }
    [data-testid="stMetricValue"] > div {
        color: white !important;
    }
    .sentiment-box {
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #374151;
        background-color: #111827;
        margin-bottom: 20px;
        color: white !important;
    }
    .sentiment-box p, .sentiment-box span, .sentiment-box div {
        color: white !important;
    }
    /* Hide Streamlit components */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display:none;}
    header {visibility: hidden;}

    /* Trend Tags Styling */
    .trend-tag {
        background: #1f2937;
        padding: 4px 12px;
        border-radius: 15px;
        font-size: 0.85rem;
        border: 1px solid #374151;
        color: white !important;
        display: inline-block;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar - Now just for Branding & Disclaimer
with st.sidebar:
    st.markdown("## 🎯 BullsEye AI")
    st.markdown("---")
    st.info("BullsEye AI, piyasa verilerini ve haberlerini otonom olarak analiz eden gelişmiş bir finansal ajandır.")
    st.markdown("---")
    st.markdown("<p style='font-size: 0.8rem; color: #9ca3af;'><b>Yasal Uyarı:</b> Bu uygulama yatırım tavsiyesi vermez. Kararlarınızı kendi araştırmalarınızla veriniz. (YTD)</p>", unsafe_allow_html=True)

# Main Search Area
st.title("🎯 BullsEye AI - Akıllı Finansal Analiz")

# Live Search State Management
if 'search_query' not in st.session_state:
    st.session_state.search_query = "Bitcoin"

# Search Input
input_query = st.text_input("Şirket, Kripto veya Emtia Ara", value=st.session_state.search_query, help="Örn: Tesla, THY, ALTIN, BTC...")

@st.cache_data(ttl=3600, show_spinner=False) # Cache search results for 1 hour
def get_cached_search(query):
    return DataAgent.search_symbols(query)

# Fetch Dynamic Results
if len(input_query) >= 2:
    with st.spinner("Öneriler hazırlanıyor..."):
        search_results = get_cached_search(input_query)
else:
    search_results = ["BTC-USD | Bitcoin"]

# Selectbox for final choice (Live Autocomplete)
# We format as "TICKER | Name"
selected_option = st.selectbox(
    "Eşleşen Sonuçlar", 
    options=search_results, 
    index=0,
    help="Doğru varlığı listeden seçerek analizi başlatın."
)

# Trend Tags
st.markdown("""
    <div style='display: flex; gap: 10px; margin-bottom: 25px;'>
        <span class='trend-tag'>🔥 Trend: THYAO</span>
        <span class='trend-tag'>🔥 Trend: BTC</span>
        <span class='trend-tag'>🔥 Trend: ALTIN</span>
    </div>
    """, unsafe_allow_html=True)

# Analysis Trigger Logic
if selected_option:
    # Parse ticker from "TICKER | Name"
    symbol = selected_option.split(" | ")[0]
    shortname = selected_option.split(" | ")[1]
    
    st.caption(f"🔍 **{shortname} ({symbol})** için otonom analiz yapılıyor...")
    
    period = "1y" # Default period
    
    # --- Cached Wrapper Functions ---
    @st.cache_data(ttl=600, show_spinner=False) # Cache for 10 minutes
    def get_cached_data(symbol, period):
        raw = DataAgent.get_data(symbol, period=period)
        if raw is not None and not raw.empty:
            return DataAgent.add_indicators(raw)
        return None

    @st.cache_data(ttl=600, show_spinner=False)
    def get_cached_sentiment(symbol):
        return SentimentAgent.get_sentiment_score(symbol)

    @st.cache_data(show_spinner=False)
    def get_cached_forecast(df):
        return PredictionModel.generate_forecast(df)
    
    with st.spinner(f"{shortname} için otonom ajanlar analiz başlatıyor..."):
        # 1. Data Agent (Cached)
        df = get_cached_data(symbol, period)
        
        if df is not None and not df.empty:
            # 2. News/Sentiment Agent (Cached)
            sentiment_score, news_headlines = get_cached_sentiment(symbol)
            
            # 3. Metrics Row
            col1, col2, col3, col4 = st.columns(4)
            current_price = df['Close'].iloc[-1]
            prev_price = df['Close'].iloc[-2]
            price_diff = ((current_price - prev_price) / prev_price) * 100
            
            # RSI Interpretation
            rsi_val = df['RSI'].iloc[-1]
            if rsi_val > 70: rsi_status = "Aşırı Alım 🔴"
            elif rsi_val < 30: rsi_status = "Aşırı Satım 🟢"
            else: rsi_status = "Normal ⚪"
            
            # 4. Prediction Model (Cached & Reused)
            forecast, sims = get_cached_forecast(df)
            direction = PredictionModel.get_forecast_direction(forecast)
            
            col1.metric("Güncel Fiyat", f"{current_price:.2f}", f"{price_diff:.2f}%")
            col2.metric("RSI Durumu", f"{rsi_val:.1f}", rsi_status, delta_color="off")
            col3.metric("Duyarlılık Skoru", f"{sentiment_score:+.2f}")
            col4.metric("7 Günlük Tahmin", direction)
            
            st.markdown("---")
            
            # --- Optimized Grid Layout ---
            main_col, side_col = st.columns([2.2, 1])
            
            with main_col:
                # 5. Candlestick + Volume Chart (Subplots)
                st.subheader("📈 Teknik Analiz Terminali")
                
                fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                                    vertical_spacing=0.03, subplot_titles=('', 'Hacim (Volume)'), 
                                    row_width=[0.2, 0.7])

                # Candlestick
                fig.add_trace(go.Candlestick(x=df['Date'],
                                open=df['Open'],
                                high=df['High'],
                                low=df['Low'],
                                close=df['Close'],
                                name="Fiyat"), row=1, col=1)

                # EMA Overlays
                fig.add_trace(go.Scatter(x=df['Date'], y=df['EMA_9'], line=dict(color='yellow', width=1.1), name="EMA 9"), row=1, col=1)
                fig.add_trace(go.Scatter(x=df['Date'], y=df['EMA_21'], line=dict(color='purple', width=1.1), name="EMA 21"), row=1, col=1)

                # Bollinger Bands
                fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Upper'], line=dict(color='rgba(173, 216, 230, 0.2)', width=0), showlegend=False), row=1, col=1)
                fig.add_trace(go.Scatter(x=df['Date'], y=df['BB_Lower'], line=dict(color='rgba(173, 216, 230, 0.2)', width=0), fill='tonexty', fillcolor='rgba(173, 216, 230, 0.1)', name="Bollinger"), row=1, col=1)

                # Volume Bars
                colors = ['#10b981' if row['Close'] >= row['Open'] else '#ef4444' for _, row in df.iterrows()]
                fig.add_trace(go.Bar(x=df['Date'], y=df['Volume'], marker_color=colors, name="Hacim"), row=2, col=1)
                fig.add_trace(go.Scatter(x=df['Date'], y=df['Vol_SMA_20'], line=dict(color='gray', width=1), name="Hacim Ort. (20)"), row=2, col=1)

                chart_config = {'displayModeBar': True, 'modeBarButtonsToRemove': ['lasso2d', 'select2d'], 'displaylogo': False}
                
                fig.update_layout(
                    template="plotly_dark", 
                    xaxis_rangeslider_visible=False, 
                    height=550, 
                    margin=dict(t=80, b=0, l=0, r=0), 
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
                    modebar=dict(orientation='h')
                )
                
                fig.update_xaxes(showgrid=False)
                fig.update_yaxes(showgrid=False)
                
                st.plotly_chart(fig, use_container_width=True, config=chart_config)

                # 6. Prediction Chart (Monte Carlo Cloud)
                st.subheader("🧠 Gelecek Projeksiyonu")
                last_history_date = df['Date'].iloc[-1]
                
                fig_forecast = go.Figure()

                # 1. Boundary Cloud (Fill)
                fig_forecast.add_trace(go.Scatter(
                    x=list(forecast['ds']) + list(forecast['ds'][::-1]),
                    y=list(forecast['yhat_upper']) + list(forecast['yhat_lower'][::-1]),
                    fill='toself', 
                    fillcolor='rgba(0, 255, 255, 0.08)', 
                    line=dict(color='rgba(255,255,255,0)'),
                    hoverinfo="skip", 
                    name="Olasılık Sınırları"
                ))
                
                # 2. Plot 100 paths with low opacity
                if sims is not None:
                    for i in range(sims.shape[1]):
                        fig_forecast.add_trace(go.Scatter(
                            x=forecast['ds'], 
                            y=sims[:, i], 
                            mode='lines',
                            line=dict(color='rgba(0, 255, 255, 0.03)', width=0.5),
                            showlegend=False,
                            hoverinfo='skip'
                        ))
                
                # 3. Highlight the Mean Path
                fig_forecast.add_trace(go.Scatter(
                    x=forecast['ds'], 
                    y=forecast['yhat'], 
                    name="Beklenen Trend", 
                    line=dict(color='cyan', width=3)
                ))
                
                fig_forecast.update_layout(
                    template="plotly_dark", 
                    height=380, 
                    margin=dict(t=80, b=10, l=0, r=0), 
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
                    modebar=dict(orientation='h'),
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=False)
                )
                st.plotly_chart(fig_forecast, use_container_width=True, config=chart_config)

            with side_col:
                # 6. Sentiment and Reasoning
                st.subheader("🤖 Ajan Analizi")
                st.caption("Piyasa Duyarlılığı")
                fig_gauge = go.Figure(go.Indicator(
                    mode = "gauge+number", value = (sentiment_score + 1) * 50,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    gauge = {
                        'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "white"},
                        'bar': {'color': "cyan"},
                        'bgcolor': "rgba(0,0,0,0)",
                        'steps': [
                            {'range': [0, 30], 'color': '#ef4444'},
                            {'range': [30, 70], 'color': '#f59e0b'},
                            {'range': [70, 100], 'color': '#10b981'}]
                    }
                ))
                fig_gauge.update_layout(template="plotly_dark", height=300, margin=dict(l=0, r=0, t=30, b=0))
                st.plotly_chart(fig_gauge, use_container_width=True)
                
                # Reasoning Engine (Strategic Data Pass)
                tech_data = {
                    'rsi': df['RSI'].iloc[-1],
                    'ema_9': df['EMA_9'].iloc[-1],
                    'ema_21': df['EMA_21'].iloc[-1],
                    'macd': df['MACD'].iloc[-1],
                    'macd_signal': df['MACD_Signal'].iloc[-1],
                    'bb_upper': df['BB_Upper'].iloc[-1],
                    'bb_lower': df['BB_Lower'].iloc[-1],
                    'volume': df['Volume'].iloc[-1],
                    'vol_sma20': df['Vol_SMA_20'].iloc[-1],
                    'last_price': df['Close'].iloc[-1]
                }
                last_val = df['Close'].iloc[-1]
                pred_val = forecast['yhat'].iloc[-1]
                pred_change = ((pred_val - last_val) / last_val) * 100
                report = ReasoningEngine.generate_report(symbol, tech_data, {'direction': direction, 'change': pred_change}, {'score': sentiment_score})
                
                # Investment Strategist UI Refactor
                with st.chat_message("assistant"):
                    st.markdown("**🎯 Strateji Özeti:**")
                    for highlight in report['spotlight']:
                        st.markdown(highlight)
                    
                    st.markdown("---")
                    
                    # Strategic Road Map in Expander
                    with st.expander("🎯 Stratejik Yol Haritası", expanded=True):
                        st.markdown(report['strategy'])

            # 7. News (Bottom Section)
            st.divider()
            st.subheader("🔔 Önemli Haber Akışı")
            for news in news_headlines[:8]:
                st.markdown(f"<p style='font-size: 0.9rem; margin-bottom: 2px;'>• <a href='{news['link']}' target='_blank'>{news['title']}</a></p>", unsafe_allow_html=True)
                st.markdown("<div style='height: 1px; background-color: #374151; margin: 4px 0;'></div>", unsafe_allow_html=True)
                
        else:
            st.error("Sembol verisi bulunamadı. Lütfen geçerli bir sembol girin.")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #6b7280;'>Yatırım tavsiyesi değildir (YTD). BullsEye AI otonom bir analiz aracıdır.</p>", unsafe_allow_html=True)

