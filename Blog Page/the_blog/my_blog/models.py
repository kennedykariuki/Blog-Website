from django.db import models
from datetime import datetime , date
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Article(models.Model):
    title = models.CharField(max_length= 255)
    header_image = models.ImageField(null = True, blank = True, upload_to = "upload/product" )
    author = models.ForeignKey(User , on_delete = models.CASCADE)
    body = models.TextField()
    category = models.ForeignKey(Category, on_delete = models.SET_NULL , null = True )
    snippet = models.CharField(max_length=255)
    publication_date = models.DateField(auto_now_add = True)
    likes = models.ManyToManyField(User , related_name = "blog_posts")

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title + " | " + str(self.author)
    
    @property
    def imageURL (self):
        try:
            url = self.header_image.url
        except:
            url = ""
        return url