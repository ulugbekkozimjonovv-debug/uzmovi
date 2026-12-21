from django.urls import path
from .views import *


urlpatterns = [
    path('', splash, name='splash'),
    path('home/', home, name='home_slash'),
    path('home.html', home, name='home'),
    path('navgeshn.html', navgeshn, name='navgeshn'),
    path('orqa.html', orqa, name='orqa'),
    path('orqa/<int:movie_id>/', orqa, name='orqa_detail'),
    path('orqa2.html', orqa2, name='orqa2'),
    path('orqa2/cartoon/<int:cartoon_id>/', cartoon_detail, name='cartoon_detail'),
    path('cartoon/<int:cartoon_id>/', cartoon_two_detail, name='cartoon_two_detail'),
    path('orqa2/<int:movie_id>/', orqa2, name='orqa2_detail'),
    path('news/<int:news_id>/', news_detail, name='news_detail'),
    path('movies/', movie_view, name='movie_view'),
]