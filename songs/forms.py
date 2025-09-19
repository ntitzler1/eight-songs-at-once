from django import forms
from .models import Song

class SongUploadForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = ['title', 'audio_file']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Song title'}),
            'audio_file': forms.FileInput(attrs={'accept': '.mp3,.wav,.ogg'})
        }