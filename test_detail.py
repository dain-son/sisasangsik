import feedparser
from datetime import datetime

def test_feed(name, url):
    print(f"\n{'='*50}")
    print(f"{name} - {url}")
    print('='*50)
    
    feed = feedparser.parse(url)
    if feed.entries:
        print(f"항목 수: {len(feed.entries)}")
        entry = feed.entries[0]
        
        print(f"제목: {entry.get('title', 'N/A')}")
        print(f"링크: {entry.get('link', 'N/A')}")
        print(f"설명: {entry.get('summary', 'N/A')[:100]}...")
        
        # 날짜 필드 확인
        print("\n날짜 관련 필드:")
        for key in ['published', 'published_parsed', 'updated', 'updated_parsed', 'created', 'created_parsed']:
            if hasattr(entry, key):
                print(f"  {key}: {getattr(entry, key)}")
        
        # 날짜 파싱 시도
        if hasattr(entry, 'published_parsed') and entry.published_parsed:
            try:
                pub_date = datetime(*entry.published_parsed[:6])
                print(f"\n파싱된 날짜: {pub_date}")
            except Exception as e:
                print(f"\n날짜 파싱 실패: {e}")
        elif hasattr(entry, 'published'):
            print(f"\npublished 문자열: {entry.published}")
    else:
        print("항목 없음")

# 테스트
test_feed("경향신문", "https://www.khan.co.kr/rss/rssdata/total_news.xml")
test_feed("한겨레", "https://www.hani.co.kr/rss/")
test_feed("중앙일보", "https://rss.joins.com")
test_feed("한국일보", "https://www.hankookilbo.com/RSS")