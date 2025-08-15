from django.db import models
from utils.base import BaseModel


class Song(BaseModel):
    title = models.CharField(max_length=255)
    artist = models.CharField(max_length=255)
    genre = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='songs/')

    
    def __str__(self):
        return self.title
