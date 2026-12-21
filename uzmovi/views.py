from django.http import Http404
from django.shortcuts import render
from .models import (
    Story, Movies, Categoriya, Janri, Yili, Mamlakati, TopMovie, Movie,
    NewsArticle, Cartoon, CartoonTwo,
)


def splash(request):
    return render(request, 'splash.html')


def home(request):
    stories = Story.objects.all()
    movies = Movies.objects.all()
    categoriyalar = Categoriya.objects.all()
    janrlar = Janri.objects.all()
    yillar = Yili.objects.all()
    mamlakatlar = Mamlakati.objects.all()
    top_movies = [
        {
            'id': movie.id,
            'rank': movie.position,
            'title': movie.title,
            'type': movie.content_type,
            'image': movie.image.url,
        }
        for movie in TopMovie.objects.filter(is_active=True)[:10]
    ]
    featured_news = NewsArticle.objects.filter(
        is_active=True,
        is_featured=True,
    ).first()

    context = {
        'stories': stories,
        'movies': movies,
        'categoriyalar': categoriyalar,
        'janrlar': janrlar,
        'yillar': yillar,
        'mamlakatlar': mamlakatlar,
        'top_movies': top_movies,
        'cartoon_movies': Cartoon.objects.filter(is_active=True),
        'cartoon_movies_2': CartoonTwo.objects.filter(is_active=True),
        'featured_news': featured_news,
    }
    return render(request, 'home.html', context)


def navgeshn(request):
    return render(request, 'navigation.html', {'story': Story.objects.all()})


def _orqa_context(movie_id=None):
    if movie_id:
        movie = TopMovie.objects.filter(id=movie_id, is_active=True).first()
    else:
        movie = TopMovie.objects.filter(is_active=True).first()

    return {
        'current_movie': movie,
        'top_movies': TopMovie.objects.filter(is_active=True)[:10],
        'stories': Story.objects.all(),
        'categoriyalar': Categoriya.objects.all(),
        'janrlar': Janri.objects.all(),
        'yillar': Yili.objects.all(),
        'mamlakatlar': Mamlakati.objects.all(),
    }


def orqa(request, movie_id=None):
    return render(request, 'orqa.html', _orqa_context(movie_id))


def orqa2(request, movie_id=None):
    context = _orqa_context(movie_id)
    context['featured_cartoon'] = TopMovie.objects.filter(
        is_active=True,
        content_type=TopMovie.ContentType.MULTFILM,
    ).first()
    return render(request, 'orqa2.html', context)


def cartoon_detail(request, cartoon_id):
    cartoon = Cartoon.objects.filter(id=cartoon_id, is_active=True).first()
    if cartoon is None:
        raise Http404('Multfilm topilmadi')

    context = _orqa_context()
    context['current_cartoon'] = cartoon
    return render(request, 'orqa2.html', context)


def cartoon_two_detail(request, cartoon_id):
    cartoon = CartoonTwo.objects.filter(id=cartoon_id, is_active=True).first()
    if cartoon is None:
        raise Http404('Multfilm topilmadi')

    return render(request, 'cartoon_detail.html', {
        'cartoon': cartoon,
    })


def news_detail(request, news_id):
    article = NewsArticle.objects.filter(id=news_id, is_active=True).first()
    if article is None:
        raise Http404('Yangilik topilmadi')
    NewsArticle.objects.filter(id=article.id).update(
        views_count=article.views_count + 1
    )
    article.refresh_from_db()

    active_articles = list(
        NewsArticle.objects.filter(is_active=True).order_by('position', 'id')
    )
    current_index = next(
        (index for index, item in enumerate(active_articles) if item.id == article.id),
        None,
    )
    previous_article = (
        active_articles[current_index - 1]
        if current_index is not None and current_index > 0
        else None
    )
    next_article = (
        active_articles[current_index + 1]
        if current_index is not None and current_index < len(active_articles) - 1
        else None
    )
    popular_articles = active_articles[:6]
    return render(request, 'news_detail.html', {
        'article': article,
        'previous_article': previous_article,
        'next_article': next_article,
        'popular_articles': popular_articles,
    })


def movie_view(request):
    movies = Movie.objects.all()
    movie_id = request.GET.get('id')
    search_query = request.GET.get('search', '').strip()

    current_movie = None

    if search_query:
        current_movie = (
            movies.filter(movie_id__iexact=search_query)
            | movies.filter(title__icontains=search_query)
            | movies.filter(short_name__icontains=search_query)
        ).first()

    if not current_movie and movie_id:
        current_movie = movies.filter(movie_id=movie_id).first()

    if not current_movie:
        current_movie = movies.first()

    context = {
        'movies': movies,
        'current_movie': current_movie,
    }
    return render(request, 'movies/index.html', context)