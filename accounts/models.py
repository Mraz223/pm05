from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    patronymic = models.CharField("Отчество", max_length=150, blank=True)
    email = models.EmailField("Email", unique=True)

    def __str__(self):
        return self.username
