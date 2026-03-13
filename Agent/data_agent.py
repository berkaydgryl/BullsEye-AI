import yfinance as yf
import pandas as pd
import requests
import urllib.parse

class DataAgent:
    """
    BullsEye AI - Data Agent
    Responsible for fetching market data and calculating indicators.
    """
    
    TURKISH_ALIAS_MAP = {
        "altın": "GC=F",
        "altin": "GC=F",
        "gümüş": "SI=F",
        "gumus": "SI=F",
        "petrol": "CL=F",
        "dolar": "USDTRY=X",
        "euro": "EURTRY=X",
        "endeks": "XU100.IS",
        "faiz": "^TNX"
    }

    @staticmethod
    def search_symbols(query):
        """
        Uses Yahoo Finance Search API to find multiple matching tickers.
        Returns a list of formatted strings: "Symbol | Name"
        """
        if not query or len(query) < 2:
            return []
            
        results = []
        low_query = query.lower().strip()
        
        # Check for Turkish Aliases first
        if low_query in DataAgent.TURKISH_ALIAS_MAP:
            alias_symbol = DataAgent.TURKISH_ALIAS_MAP[low_query]
            # We add a descriptive name for the UI
            alias_name = query.capitalize()
            results.append(f"{alias_symbol} | {alias_name} (Özel Eşleşme)")

        try:
            encoded_query = urllib.parse.quote(query)
            url = f"https://query2.finance.yahoo.com/v1/finance/search?q={encoded_query}&quotesCount=5"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers)
            data = response.json()
            
            if 'quotes' in data:
                for match in data['quotes']:
                    symbol = match.get('symbol')
                    name = match.get('shortname') or match.get('longname') or symbol
                    
                    # Avoid duplicates if alias was already added
                    if not any(symbol in r for r in results):
                        results.append(f"{symbol} | {name}")
            return results
        except Exception as e:
            print(f"Search API error: {e}")
            
        return results

    @staticmethod
    def normalize_symbol(symbol):
        """
        Normalizes various symbol formats to yfinance standards.
        - ASELS -> ASELS.IS
        - BTC/USDT -> BTC-USD
        - BTC -> BTC-USD
        """
        if not symbol:
            return symbol
            
        symbol = str(symbol).upper().strip()
        
        # Crypto handling
        symbol = symbol.replace("/", "-")
        if "-" not in symbol and symbol in ["BTC", "ETH", "SOL", "BNB", "XRP", "ADA", "DOGE"]:
            symbol = f"{symbol}-USD"
        elif "-USDT" in symbol:
            symbol = symbol.replace("-USDT", "-USD")
            
        # BIST handling (Simple heuristic: 4-5 letter uppercase strings often BIST if not already marked)
        if "." not in symbol and "-" not in symbol:
            # Common BIST tickers or 4-5 chars
            if len(symbol) >= 4 and len(symbol) <= 6:
                symbol = f"{symbol}.IS"
                
        return symbol

    @staticmethod
    def get_data(symbol, period="1y", interval="1d"):
        """
        Fetches historical data using yfinance.
        """
        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period, interval=interval)
            
            if df.empty:
                return None
                
            df = df.reset_index()
            return df
        except Exception as e:
            print(f"Error fetching data: {e}")
            return None

    @staticmethod
    def add_indicators(df):
        """
        Adds technical indicators (RSI, EMA, MACD, Bollinger, Volume SMA) manually.
        """
        if df is None or df.empty:
            return None
            
        # 1. RSI Calculation (Manual)
        window_length = 14
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).fillna(0)
        loss = (-delta.where(delta < 0, 0)).fillna(0)
        
        avg_gain = gain.rolling(window=window_length).mean()
        avg_loss = loss.rolling(window=window_length).mean()
        
        rs = avg_gain / avg_loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # 2. SMA 20 & 50
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()

        # 3. EMA 9 & 21
        df['EMA_9'] = df['Close'].ewm(span=9, adjust=False).mean()
        df['EMA_21'] = df['Close'].ewm(span=21, adjust=False).mean()

        # 4. MACD (12, 26, 9)
        ema_12 = df['Close'].ewm(span=12, adjust=False).mean()
        ema_26 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = ema_12 - ema_26
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']

        # 5. Bollinger Bands (20, 2)
        df['BB_Mid'] = df['Close'].rolling(window=20).mean()
        df['BB_Std'] = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Mid'] + (df['BB_Std'] * 2)
        df['BB_Lower'] = df['BB_Mid'] - (df['BB_Std'] * 2)

        # 6. Volume SMA 20
        df['Vol_SMA_20'] = df['Volume'].rolling(window=20).mean()
        
        return df
