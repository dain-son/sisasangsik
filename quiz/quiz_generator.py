from openai import OpenAI
import json
import random
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

class QuizGenerator:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv('OPENAI_API_KEY')
        )
    
    def generate_quiz(self, articles, num_questions=10):
        if not articles:
            return []
        
        random.shuffle(articles)
        selected_articles = articles[:min(len(articles), 15)]
        
        news_content = self._prepare_news_content(selected_articles)
        
        prompt = f"""다음 뉴스 기사들을 바탕으로 상식 퀴즈 문제 {num_questions}개를 만들어주세요.

뉴스 내용:
{news_content}

요구사항:
1. 각 문제는 4지선다형 객관식 문제여야 합니다
2. 정답은 반드시 1개만 있어야 합니다
3. 문제는 최근 시사상식을 테스트할 수 있어야 합니다
4. 난이도는 중급 정도로 설정해주세요
5. 각 문제에 대해 간단한 해설을 포함해주세요

다음 JSON 형식으로 응답해주세요:
{{
  "questions": [
    {{
      "id": 1,
      "question": "문제 내용",
      "options": ["선택지1", "선택지2", "선택지3", "선택지4"],
      "correct_answer": 0,
      "explanation": "정답 해설",
      "source": "관련 뉴스 출처"
    }}
  ]
}}

반드시 정확한 JSON 형식으로만 응답해주세요."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "당신은 뉴스 기사를 바탕으로 시사상식 퀴즈를 만드는 전문가입니다. 정확한 JSON 형식으로만 응답합니다."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=3000,
                response_format={"type": "json_object"}
            )
            
            quiz_data = json.loads(response.choices[0].message.content)
            return quiz_data.get('questions', [])
            
        except Exception as e:
            print(f"Error generating quiz: {e}")
            return self._generate_fallback_quiz(selected_articles, num_questions)
    
    def _prepare_news_content(self, articles):
        content = []
        for i, article in enumerate(articles, 1):
            content.append(f"{i}. [{article['source']}] {article['title']}")
            if article.get('summary'):
                content.append(f"   내용: {article['summary'][:200]}")
            content.append("")
        return "\n".join(content)
    
    def _generate_fallback_quiz(self, articles, num_questions):
        questions = []
        used_articles = set()
        
        for i in range(min(num_questions, len(articles))):
            article = None
            for _ in range(len(articles)):
                idx = random.randint(0, len(articles) - 1)
                if idx not in used_articles:
                    article = articles[idx]
                    used_articles.add(idx)
                    break
            
            if not article:
                continue
            
            question_types = [
                self._make_source_question,
                self._make_date_question,
                self._make_keyword_question
            ]
            
            question_func = random.choice(question_types)
            question_data = question_func(article, i + 1)
            if question_data:
                questions.append(question_data)
        
        return questions
    
    def _make_source_question(self, article, q_id):
        sources = ['조선일보', '동아일보', '중앙일보', '한국일보', '경향신문', '한겨레신문']
        correct_source = article['source']
        wrong_sources = [s for s in sources if s != correct_source]
        random.shuffle(wrong_sources)
        
        options = [correct_source] + wrong_sources[:3]
        random.shuffle(options)
        correct_idx = options.index(correct_source)
        
        return {
            "id": q_id,
            "question": f"다음 기사는 어느 언론사에서 보도한 것입니까? '{article['title'][:50]}...'",
            "options": options,
            "correct_answer": correct_idx,
            "explanation": f"이 기사는 {correct_source}에서 보도한 내용입니다.",
            "source": correct_source
        }
    
    def _make_date_question(self, article, q_id):
        correct_date = article['date'].strftime('%Y년 %m월')
        dates = [
            article['date'].strftime('%Y년 %m월'),
            (article['date'].replace(month=(article['date'].month % 12) + 1)).strftime('%Y년 %m월'),
            (article['date'].replace(month=((article['date'].month - 2) % 12) + 1)).strftime('%Y년 %m월'),
            '2024년 1월'
        ]
        dates = list(set(dates))
        if len(dates) < 4:
            dates.append('2023년 12월')
        
        random.shuffle(dates)
        correct_idx = dates.index(correct_date)
        
        return {
            "id": q_id,
            "question": f"다음 기사가 보도된 시기는 언제입니까? '{article['title'][:50]}...'",
            "options": dates[:4],
            "correct_answer": correct_idx,
            "explanation": f"이 기사는 {correct_date}에 보도되었습니다.",
            "source": article['source']
        }
    
    def _make_keyword_question(self, article, q_id):
        keywords = article['title'].split()
        if len(keywords) < 3:
            return None
        
        keyword = random.choice([k for k in keywords if len(k) > 2])
        
        return {
            "id": q_id,
            "question": f"최근 '{keyword}'와 관련된 뉴스를 보도한 언론사는?",
            "options": [article['source'], '조선일보', '동아일보', '중앙일보'][:4],
            "correct_answer": 0,
            "explanation": f"'{keyword}' 관련 기사는 {article['source']}에서 보도했습니다.",
            "source": article['source']
        }