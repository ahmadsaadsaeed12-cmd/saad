from django.db import models
from django.contrib.auth.models import User





class Genre(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name
class author(models.Model):
    name=models.CharField(max_length=100)
    biography=models.TextField(null=True,blank=True)
    def __str__(self):
        return self.name
class Book(models.Model):
    name=models.CharField(max_length=200)
    author=models.ForeignKey(author,on_delete=models.CASCADE)
    genres=models.ManyToManyField(Genre)
    published_date=models.DateField(null=True,blank=True)
    added_by=models.ForeignKey(User, on_delete=models.CASCADE)
    #Pcover=models.ImageField(upload_to='book_covers/',null=True,blank=True)
    description=models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    

    

# Create your models here.
