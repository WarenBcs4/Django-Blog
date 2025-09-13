from django.db import models

# Create your models here.

class Post(models.Model):
    name = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


def _str_(self):
    return self.name
    
