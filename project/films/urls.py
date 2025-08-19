from django.urls import path
from .views import index, movies_by_genre, movie_detail

urlpatterns = [
    path('', index, name="index"),
    path('genre/<int:genre_id>/', movies_by_genre, name="by_genre"),
    path('movie/<int:movie_id>/', movie_detail, name="detail"),
]