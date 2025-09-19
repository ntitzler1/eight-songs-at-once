from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload_song, name='upload_song'),
    path('api/random-songs/', views.get_random_songs, name='random_songs'),
]