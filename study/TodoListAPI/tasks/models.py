from django.db import models
from django.conf import settings

# Create your models here.


class Todo(models.Model):
    title = models.TextField()
    description = models.TextField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="todos",
    )
