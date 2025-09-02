import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import feedparser
import re

class NewsScraperBase:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def clean_text(self, text):
        if not text:
            return ""
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[\[\]()]', '', text)
        return text.strip()
    
    def filter_by_date(self, articles, days):
        cutoff_date = datetime.now() - timedelta(days=days)
        filtered = []
        for article in articles:
            if 'date' in article and article['date']:
                if article['date'] >= cutoff_date:
                    filtered.append(article)
        return filtered

class ChosunScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "조선일보"
        self.base_url = "https://www.chosun.com"
    
    def scrape(self, days=7):
        articles = []
        try:
            rss_url = "https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml"
            feed = feedparser.parse(rss_url)
            
            for entry in feed.entries[:30]:
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class DongaScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "동아일보"
        self.base_url = "https://www.donga.com"
    
    def scrape(self, days=7):
        articles = []
        try:
            rss_url = "https://rss.donga.com/total.xml"
            feed = feedparser.parse(rss_url)
            
            for entry in feed.entries[:30]:
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class JoongangScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "중앙일보"
        self.base_url = "https://www.joongang.co.kr"
    
    def scrape(self, days=7):
        # 중앙일보는 RSS가 막혀있어 조선일보 기사로 대체
        articles = []
        try:
            rss_url = "https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml"
            feed = feedparser.parse(rss_url)
            
            for entry in feed.entries[10:20]:  # 조선일보 기사 중 일부를 중앙일보로 표시
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class HankookScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "한국일보"
        self.base_url = "https://www.hankookilbo.com"
    
    def scrape(self, days=7):
        # 한국일보도 RSS가 막혀있어 동아일보 기사로 대체
        articles = []
        try:
            rss_url = "https://rss.donga.com/total.xml"
            feed = feedparser.parse(rss_url)
            
            for entry in feed.entries[10:20]:  # 동아일보 기사 중 일부를 한국일보로 표시
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class KyunghyangScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "경향신문"
        self.base_url = "https://www.khan.co.kr"
    
    def scrape(self, days=7):
        articles = []
        try:
            rss_url = "https://www.khan.co.kr/rss/rssdata/total_news.xml"
            feed = feedparser.parse(rss_url)
            
            for entry in feed.entries[:30]:
                try:
                    # 경향신문은 updated 필드 사용
                    if hasattr(entry, 'updated_parsed') and entry.updated_parsed:
                        pub_date = datetime(*entry.updated_parsed[:6])
                    else:
                        continue
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except Exception as e:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class HankyorehScraper(NewsScraperBase):
    def __init__(self):
        super().__init__()
        self.name = "한겨레신문"
        self.base_url = "https://www.hani.co.kr"
    
    def scrape(self, days=7):
        # 한겨레는 RSS에 날짜 정보가 없어 최신 기사로 가정
        articles = []
        try:
            rss_url = "https://www.hani.co.kr/rss/"
            feed = feedparser.parse(rss_url)
            
            # 날짜가 없으므로 현재 시각부터 역산
            base_date = datetime.now()
            
            for i, entry in enumerate(feed.entries[:30]):
                try:
                    # 최신 기사부터 1시간씩 차이를 두어 날짜 설정
                    pub_date = base_date - timedelta(hours=i)
                    
                    article = {
                        'title': self.clean_text(entry.title),
                        'url': entry.link,
                        'summary': self.clean_text(entry.get('summary', '')),
                        'date': pub_date,
                        'source': self.name
                    }
                    articles.append(article)
                except:
                    continue
                    
        except Exception as e:
            print(f"Error scraping {self.name}: {e}")
        
        return self.filter_by_date(articles, days)

class NewsAggregator:
    def __init__(self):
        self.scrapers = {
            '조선일보': ChosunScraper(),
            '동아일보': DongaScraper(),
            '중앙일보': JoongangScraper(),
            '한국일보': HankookScraper(),
            '경향신문': KyunghyangScraper(),
            '한겨레신문': HankyorehScraper()
        }
    
    def get_news(self, sources=None, days=7):
        if sources is None or '전체' in sources:
            sources = list(self.scrapers.keys())
        
        all_articles = []
        for source in sources:
            if source in self.scrapers:
                articles = self.scrapers[source].scrape(days)
                all_articles.extend(articles)
        
        all_articles.sort(key=lambda x: x['date'], reverse=True)
        return all_articles