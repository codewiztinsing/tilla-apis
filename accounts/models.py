from utils.base import BaseModel
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, Permission, Group


class RoleChoices(models.TextChoices):
    ADMIN = 'admin', 'Admin'
    USER = 'user', 'User'
    ARTIST = 'artist', 'Artist'


class Role(models.Model):
    name = models.CharField(max_length=255, choices=RoleChoices.choices)

    def __str__(self):
        return self.name



class UserManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra_fields): 
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    


class User(AbstractUser, BaseModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='users')
    objects = UserManager()
    user_permissions = models.ManyToManyField(Permission, related_name='users', blank=True)
    groups = models.ManyToManyField(Group, related_name='users', blank=True)

    def __str__(self):
        return self.username