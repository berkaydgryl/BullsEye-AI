# 🎯 BullsEye AI - Akıllı Finansal Analiz & Strateji Terminali

BullsEye AI, piyasa verilerini, teknik göstergeleri ve haber duyarlılığını bir araya getirerek yatırımcılara bilimsel modellere dayalı stratejiler sunan otonom bir finansal ajan dashboard'udur.

![BullsEye AI Terminal](C:\Users\berka\.gemini\antigravity\brain\9ab645fd-40ec-4d42-a113-9de2946238b3\final_terminal_1773443351411.png)

## 🚀 Öne Çıkan Özellikler

### 📊 Profesyonel Teknik Terminal
Candlestick grafikler, EMA 9/21, Bollinger Bantları ve Hacim (Volume) analizi ile tam teşekküllü teknik görünüm. Barlar fiyat yönüne göre otomatik renk alır.

![Teknik Analiz](C:\Users\berka\.gemini\antigravity\brain\9ab645fd-40ec-4d42-a113-9de2946238b3\final_terminal_1773443351411.png)

### 🧠 Monte Carlo Projeksiyonu & Ajan Analizi
Geometric Brownian Motion (GBM) algoritmasını kullanarak varlığın son 30 günlük volatilitesine dayalı 100 farklı gelecek senaryosu ve yapay zeka tarafından sentezlenen stratejik yol haritası.

![Monte Carlo ve Analiz](C:\Users\berka\.gemini\antigravity\brain\9ab645fd-40ec-4d42-a113-9de2946238b3\final_strategist_1773443359383.png)

### ⚡ Hızlı Özet ve Metrikler
Anlık fiyat değişimleri, RSI durumu ve duyarlılık skorları ile piyasa nabzını saniyeler içinde ölçün.

![Metrikler](C:\Users\berka\.gemini\antigravity\brain\9ab645fd-40ec-4d42-a113-9de2946238b3\final_metrics_1773443341713.png)

### 🔔 Haber Akışı
Piyasayı etkileyen önemli gelişmeleri anlık olarak takip edin.

![Haber Akışı](C:\Users\berka\.gemini\antigravity\brain\9ab645fd-40ec-4d42-a113-9de2946238b3\final_news_feed_1773443456054.png)

## 🏗️ Teknik Mimari

BullsEye AI, modüler bir ajan yapısı üzerine kurulmuştur:

```mermaid
graph TD
    User([Kullanıcı]) --> UI[Streamlit Dashboard]
    UI --> DA[Data Agent - Veri Çekme & İndikatörler]
    UI --> SA[Sentiment Agent - Haber & Duyarlılık]
    DA --> PM[Prediction Model - Monte Carlo GBM]
    DA & SA & PM --> RE[Reasoning Engine - Strateji Sentezi]
    RE --> UI
```

### 1. Data Agent (`Agent/data_agent.py`)
YFinance üzerinden ham verileri çeker ve manuel olarak EMA, RSI, MACD ve Bollinger Bantlarını hesaplar. Sembol bazlı aramaları ve Türk piyasası takma adlarını (altın, petrol vb.) yönetir.

### 2. Prediction Model (`Agent/prediction_model.py`)
Lineer modellerin aksine, finansal piyasaların rastlantısal doğasına uygun Monte Carlo simülasyonları gerçekleştirir. 100 farklı olasılık bulutu oluşturarak "Beklenen Trend"i hesaplar.

### 3. Sentiment Agent (`Agent/sentiment_agent.py`)
Haber kaynaklarından (News API/RSS) aldığı verileri NLP teknikleriyle analiz ederek piyasanın moral durumunu -1 ile +1 arasında skorlar.

### 4. Reasoning Engine (`Agent/reasoning_engine.py`)
Sistemin beynidir. Teknik verileri, simülasyon sonuçlarını ve duyarlılık skorunu birleştirerek:
- Hacim teyidi yapar (Boğa/Ayı tuzaklarını tespit eder).
- Dinamik strateji haritası oluşturur.

## 🛠️ Kurulum

Projeyi yerelinizde çalıştırmak için:

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/users/BullsEyeAI.git
   cd BullsEyeAI
   ```

2. Sanal ortam oluşturun ve bağımlılıkları yükleyin:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Uygulamayı başlatın:
   ```bash
   streamlit run app.py
   ```

## ⚖️ Yasal Uyarı
Bu proje eğitim ve analiz amaçlıdır. Verilen stratejiler kar amaçlı yatırım tavsiyesi (YTD) niteliğinde değildir.

---
*Geliştiren: BullsEye AI Team*
