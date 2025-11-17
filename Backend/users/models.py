from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    fullName = models.CharField(max_length=255)
    mobile = models.CharField(max_length=255, unique=True)
    
     # username, email, password come from AbstractUser

    def __str__(self):
        return self.username
