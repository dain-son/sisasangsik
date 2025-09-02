import feedparser
from datetime import datetime

urls = {
    '중앙일보': [
        "https://rss.joins.com/joins_news_list.xml",
        "https://rss.joins.com/sonagi/joins_sonagi_total_list.xml",
        "https://www.joongang.co.kr/rss/default.xml"
    ],
    '한국일보': [
        "https://www.hankookilbo.com/RSS/latest.xml",
        "https://rss.hankookilbo.com/hankookilbo-news.xml",
        "https://www.hankookilbo.com/RSS"
    ],
    '경향신문': [
        "https://www.khan.co.kr/rss/rssdata/total_news.xml",
        "https://khan.co.kr/rss/rssdata/kh_news.xml",
        "https://www.khan.co.kr/rss/rssdata/kh_news.xml"
    ],
    '한겨레': [
        "https://www.hani.co.kr/rss/",
        "https://www.hani.co.kr/rss/newslist/",
        "http://www.hani.co.kr/rss/"
    ]
}

for name, url_list in urls.items():
    print(f"\n{name} 테스트:")
    for url in url_list:
        try:
            print(f"  시도: {url}")
            feed = feedparser.parse(url)
            if feed.entries:
                print(f"    ✓ 성공! {len(feed.entries)}개 항목")
                if feed.entries[0].get('published_parsed'):
                    pub_date = datetime(*feed.entries[0].published_parsed[:6])
                    print(f"    최신 날짜: {pub_date}")
                break
            else:
                print(f"    ✗ 항목 없음")
        except Exception as e:
            print(f"    ✗ 에러: {e}")