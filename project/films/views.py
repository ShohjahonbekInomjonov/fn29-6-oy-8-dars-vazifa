from django.shortcuts import render
from .models import Genre, Movie

# Create your views here.


def index(request):
    movies = Movie.objects.all()
    genres = Genre.objects.all()
    context = {
        "movies": movies,
        "genres": genres,
        "title": "Asosiy Sahifa"
    }
    return render(request, 'films/index.html', context=context)


def movies_by_genre(request, genre_id: int):
    genre = Genre.objects.get(id=genre_id)
    movies = Movie.objects.filter(genre_id=genre_id)
    genres = Genre.objects.all()
    context = {
        "movies": movies,
        "genres": genres,
        "title": genre.name
    }
    return render(request, 'films/index.html', context=context)


def movie_detail(request, movie_id: int):
    movie = Movie.objects.get(pk=movie_id)
    context = {
        "movie": movie,
        "title": movie.title
    }
    return render(request, 'films/detail.html', context)

