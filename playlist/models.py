from django.db import models
from utils.base import BaseModel



class Playlist(BaseModel):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='playlists')
    name = models.CharField(max_length=255)
    songs = models.ManyToManyField('songs.Song', related_name='playlists')

    def __str__(self):
        return self.name
