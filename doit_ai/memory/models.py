from django.db import models

# Create your models here.
class UserMemory(models.Model):
    user_id = models.IntegerField()
    preference = models.TextField()