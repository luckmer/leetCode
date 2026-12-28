from django.db import models

# Create your models here.


class userAccount(models.Model):
    username = models.TextField()
    password = models.TextField()
    email = models.EmailField(default="")
