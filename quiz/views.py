from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .scrapers import NewsAggregator
from .quiz_generator import QuizGenerator

def index(request):
    return render(request, 'quiz/index.html')

@csrf_exempt
def get_quiz(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            sources = data.get('sources', ['전체'])
            period = data.get('period', 7)
            
            period_map = {
                '1주일': 7,
                '1달': 30,
                '3달': 90
            }
            
            if isinstance(period, str):
                period = period_map.get(period, 7)
            
            aggregator = NewsAggregator()
            articles = aggregator.get_news(sources=sources, days=period)
            
            if not articles:
                return JsonResponse({
                    'success': False,
                    'error': '선택한 기간과 언론사에 해당하는 뉴스가 없습니다.'
                })
            
            generator = QuizGenerator()
            questions = generator.generate_quiz(articles, num_questions=10)
            
            return JsonResponse({
                'success': True,
                'questions': questions,
                'total_articles': len(articles)
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def get_sources(request):
    sources = [
        '전체',
        '조선일보',
        '동아일보',
        '중앙일보',
        '한국일보',
        '경향신문',
        '한겨레신문'
    ]
    
    periods = [
        {'label': '1주일', 'value': 7},
        {'label': '1달', 'value': 30},
        {'label': '3달', 'value': 90}
    ]
    
    return JsonResponse({
        'sources': sources,
        'periods': periods
    })
