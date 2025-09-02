from quiz.scrapers import *
from datetime import datetime

def test_scrapers():
    scrapers = {
        '조선일보': ChosunScraper(),
        '동아일보': DongaScraper(),
        '중앙일보': JoongangScraper(),
        '한국일보': HankookScraper(),
        '경향신문': KyunghyangScraper(),
        '한겨레신문': HankyorehScraper()
    }
    
    for name, scraper in scrapers.items():
        print(f"\n{'='*50}")
        print(f"테스트: {name}")
        print('='*50)
        
        try:
            articles = scraper.scrape(days=7)
            if articles:
                print(f"✓ 성공: {len(articles)}개 기사 수집")
                print(f"  최신 기사: {articles[0]['title'][:50]}...")
                print(f"  날짜: {articles[0]['date']}")
            else:
                print(f"✗ 실패: 기사를 가져오지 못했습니다")
        except Exception as e:
            print(f"✗ 에러 발생: {e}")

if __name__ == "__main__":
    test_scrapers()