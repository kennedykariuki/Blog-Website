from django.contrib import admin
from my_blog.models import Article , Category , Profile , Comment

# Register your models here.
admin.site.register(Article)
admin.site.register(Category)
admin.site.register(Profile)
admin.site.register(Comment)