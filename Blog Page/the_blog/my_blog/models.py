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
    
class Profile(models.Model):
    user = models.OneToOneField(User , null = True , on_delete=models.CASCADE)
    bio = models.TextField(max_length = 255, default = "Welcome To My Profile")
    profile_picture = models.ImageField(null = True, blank = True, upload_to = "upload/product" )
    your_website_url = models.CharField(max_length= 255, null = True , blank = True)
    facebook_url = models.CharField(max_length= 255, null = True , blank = True)
    instagram_url = models.CharField(max_length= 255, null = True , blank = True)
    twitter_url = models.CharField(max_length= 255, null = True , blank = True)
    github_url = models.CharField(max_length= 255, null = True , blank = True)

    def __str__(self):
        return str(self.user)
    
    @property
    def ProfilePictureURL(self):
        try:
            url = self.profile_picture.url
        except:
            url = ""
        return url
    

class Comment(models.Model):
    post = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="comments")
    name = models.CharField(max_length=255)
    body = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.post.title + " | " + self.name