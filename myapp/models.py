from django.db import models

# Create your models here.

class Person(models.Model):
    username = models.CharField(max_length=255)
    first_name =models.CharField(max_length=255)
    last_name =models.CharField(max_length=255)
    age = models.IntegerField()
    email=models.EmailField()
    phone_number=models.CharField(max_length=50)
    about = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.username
