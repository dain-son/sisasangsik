from django.urls import path
from . import views

app_name = 'quiz'
urlpatterns = [
    path('', views.index, name='index'),
    path('api/quiz/', views.get_quiz, name='get_quiz'),
    path('api/sources/', views.get_sources, name='get_sources'),
]