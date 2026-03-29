# Create your models here.
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    time = models.DateTimeField()
    status = models.CharField(max_length=50, default="pending")

    def __str__(self):
        return self.title
