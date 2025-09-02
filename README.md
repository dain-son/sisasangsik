# 뉴스 상식 퀴즈 웹사이트

언론사별 최신 뉴스를 스크래핑하여 상식 퀴즈를 생성하는 Django 웹 애플리케이션입니다.

## 기능

- 6개 종합일간지(조선일보, 동아일보, 중앙일보, 한국일보, 경향신문, 한겨레신문) 뉴스 스크래핑
- 기간별 선택: 최근 1주일, 1달, 3달
- 언론사별 선택 가능
- OpenAI API를 통한 자동 퀴즈 생성
- 10문제 객관식 퀴즈
- 정답 해설 제공

## 설치 방법

### 1. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 환경 변수 설정
`.env.example` 파일을 복사하여 `.env` 파일 생성:
```bash
cp .env.example .env
```

`.env` 파일을 열고 OpenAI API 키 입력:
```
OPENAI_API_KEY=your_actual_openai_api_key_here
```

### 3. 데이터베이스 마이그레이션
```bash
python manage.py migrate
```

### 4. 서버 실행
```bash
python manage.py runserver
```

### 5. 웹사이트 접속
브라우저에서 http://localhost:8000 접속

## 사용 방법

1. 원하는 언론사 선택 (전체 또는 개별 선택)
2. 기간 선택 (1주일, 1달, 3달)
3. "퀴즈 시작" 버튼 클릭
4. 10개의 객관식 문제 풀기
5. 결과 확인 및 정답 해설 확인

## 프로젝트 구조

```
sangsik/
├── news_quiz/          # Django 프로젝트 설정
├── quiz/               # 메인 앱
│   ├── scrapers.py     # 뉴스 스크래핑 모듈
│   ├── quiz_generator.py # OpenAI API 퀴즈 생성
│   ├── views.py        # Django 뷰
│   ├── urls.py         # URL 라우팅
│   ├── templates/      # HTML 템플릿
│   └── static/         # CSS, JS 파일
├── requirements.txt    # 필요 패키지 목록
└── .env               # 환경 변수 (생성 필요)
```

## 주의사항

- OpenAI API 키가 필요합니다
- 뉴스 스크래핑은 각 언론사의 RSS 피드를 사용합니다
- 과도한 요청은 피해주세요

## 향후 확장 계획

- 지상파 방송사 (MBC, KBS, SBS) 추가
- 종편 (JTBC, 채널A, TV조선, MBN) 추가
- 경제지 (한국경제, 매일경제, 서울경제) 추가
- 통신사 (연합뉴스, 뉴시스, 뉴스1) 추가