import feedparser
import urllib.parse

class SentimentAgent:
    """
    BullsEye AI - Sentiment Agent
    Fetches news from Google News RSS and performs keyword-based scoring.
    """
    
    POSITIVE_WORDS = [
        'rekor', 'artış', 'yükseliş', 'kazanç', 'büyüme', 'pozitif', 'alım', 
        'dev', 'anlaşma', 'kâr', 'başarı', 'destek', 'yukarı', 'patlama',
        'bullish', 'growth', 'profit', 'surge', 'record'
    ]
    
    NEGATIVE_WORDS = [
        'düşüş', 'kayıp', 'risk', 'negatif', 'satış', 'kriz', 'zarar', 
        'iflas', 'gerileme', 'durgunluk', 'korku', 'aşağı', 'çöküş',
        'bearish', 'loss', 'decline', 'fear', 'crash', 'bankruptcy'
    ]

    @staticmethod
    def get_sentiment_score(symbol):
        """
        Fetches last 10 news headers for the symbol and calculates a score between -1 and 1.
        """
        encoded_query = urllib.parse.quote(f"{symbol} borsa haber")
        rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=tr&gl=TR&ceid=TR:tr"
        
        feed = feedparser.parse(rss_url)
        entries = feed.entries[:10]
        
        if not entries:
            return 0, []

        total_score = 0
        news_list = []
        
        for entry in entries:
            title = entry.title.lower()
            news_list.append({
                'title': entry.title,
                'link': entry.link
            })
            
            # Simple keyword scoring
            score = 0
            for word in SentimentAgent.POSITIVE_WORDS:
                if word in title:
                    score += 1
            for word in SentimentAgent.NEGATIVE_WORDS:
                if word in title:
                    score -= 1
            
            # Normalize title score
            if score > 0: total_score += 1
            elif score < 0: total_score -= 1
            
        # Overall normalized score (-1 to 1)
        normalized_score = total_score / len(entries)
        return normalized_score, news_list
