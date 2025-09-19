from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Song
from .forms import SongUploadForm
import random

def index(request):
    songs = Song.objects.all()
    return render(request, 'songs/index.html', {'songs': songs})

def upload_song(request):
    if request.method == 'POST':
        form = SongUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = SongUploadForm()
    return render(request, 'songs/upload.html', {'form': form})

def get_random_songs(request):
    selected_id = request.GET.get('selected_id')
    all_songs = list(Song.objects.exclude(id=selected_id))

    if len(all_songs) < 7:
        # If we don't have enough songs, repeat some
        random_songs = random.choices(all_songs, k=7)
    else:
        random_songs = random.sample(all_songs, 7)

    song_data = [{'id': song.id, 'title': song.title, 'url': song.audio_file.url} for song in random_songs]
    return JsonResponse({'songs': song_data})
