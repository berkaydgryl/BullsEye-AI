class ReasoningEngine:
    """
    BullsEye AI - Reasoning Engine
    Synthesizes technical data, predictions, and sentiment into a logical report.
    """
    
    @staticmethod
    def generate_report(symbol, tech_data, forecast_data, sentiment_data):
        """
        BullsEye AI - Investment Strategist Logic (Advanced)
        Integrates EMA, MACD, Bollinger, and Volume into a strategic report.
        """
        # Data Extraction
        rsi = tech_data.get('rsi', 50)
        ema9 = tech_data.get('ema_9', 0)
        ema21 = tech_data.get('ema_21', 0)
        macd = tech_data.get('macd', 0)
        macd_signal = tech_data.get('macd_signal', 0)
        bb_upper = tech_data.get('bb_upper', 0)
        bb_lower = tech_data.get('bb_lower', 0)
        volume = tech_data.get('volume', 1)
        vol_sma20 = tech_data.get('vol_sma20', 1)
        last_price = tech_data.get('last_price', ema21)
        
        direction = forecast_data.get('direction', 'Natural')
        sentiment_score = sentiment_data.get('score', 0)
        
        # --- 1. Strategic Spotlight (Interpretation Focused) ---
        spotlight = []
        
        # Volume & Price Confirmation
        vol_ratio = volume / vol_sma20 if vol_sma20 > 0 else 1
        is_bullish = last_price > ema21
        
        if is_bullish and vol_ratio > 1.2:
            vol_comment = "Yükseliş hacimle destekleniyor, trendin devam etme olasılığı yüksek."
        elif is_bullish and vol_ratio < 0.8:
            vol_comment = "Fiyat yükseliyor ancak hacim zayıf; bir boğa tuzağı veya yorgunluk ihtimali var."
        elif not is_bullish and vol_ratio > 1.2:
            vol_comment = "Düşüşte hacim artışı var, satış baskısı henüz sönümlenmedi."
        else:
            vol_comment = "İşlem hacmi ortalamaya yakın, piyasada 'bekle-gör' hakim."
        spotlight.append(vol_comment)
        
        # EMA and MACD Momentum
        if ema9 > ema21 and macd > macd_signal:
            momentum_comment = "EMA kesişimi ve MACD pozitif bölgede; kısa vadeli momentum boğaların lehine."
        elif ema9 < ema21 and macd < macd_signal:
            momentum_comment = "Kısa vadeli ortalamalar aşağı yönlü ve MACD zayıf; düşüş trendi baskın."
        else:
            momentum_comment = "Momentum göstergeleri karışık sinyaller veriyor, net bir yön tayini zor."
        spotlight.append(momentum_comment)

        # Bollinger Band Status
        if last_price >= bb_upper:
            bb_comment = "Fiyat Bollinger üst bandına çarptı; teknik olarak aşırı ısınma ve kâr satışı riski mevcut."
        elif last_price <= bb_lower:
            bb_comment = "Fiyat Bollinger alt bandında; bu bölgeden bir tepki alımı gelebilir."
        else:
            bb_comment = "Fiyat bantların içinde dengeli seyrediyor."
        spotlight.append(bb_comment)

        # --- 2. Strategic Road Map (Actionable Strategy) ---
        support = ema21 if ema21 > 0 else last_price * 0.95
        resistance = bb_upper if bb_upper > 0 else last_price * 1.05
        stop_loss = support * 0.98
        target = resistance * 1.05
        
        # Determine recommended action text
        if ema9 > ema21 and vol_ratio > 1:
            action_text = f"Hacim destekli EMA 21 ({ema21:.2f}) kırılımı ve MACD onayıyla birlikte girişler kademeli olarak değerlendirilebilir."
        else:
            action_text = f"Mevcut seviyeler direnç bölgelerine yakın veya hacim desteğinden yoksun. Yeni pozisyonlar için {support:.2f} desteğinin test edilmesi beklenmeli."

        strategy_md = f"""
**📍 Giriş/Çıkış Stratejisi:**
{action_text}

**🛡️ Risk Yönetimi (Zarar Kes):**
Ana risk seviyesi **{stop_loss:.2f}** olarak takip edilmelidir. MACD'nin negatif bölgeye sarkması durumunda stop mesafesi daraltılmalıdır.

**🏁 Hedef Bölgesi (Kâr Al):**
İlk teknik direnç Bollinger üst bandı olan **{resistance:.2f}** seviyesidir. Bu bölgede fiyatta yavaşlama görülürse kâr realizasyonu yapılabilir.
        """
        
        return {
            "spotlight": spotlight,
            "strategy": strategy_md,
            "conclusion": momentum_comment
        }
