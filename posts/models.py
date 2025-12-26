from typing import Iterable
from django.db import models
from django.conf import settings
from django.utils.text import slugify

# Create your models here.

class Post(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    image = models.ImageField(upload_to = 'images/%y/%m/%d')
    caption = models.CharField()
    title = models.CharField(max_length = 200)
    slug = models.SlugField(max_length = 200, blank = True)# ساختن url مرتب و قابل خواندن
    created = models.DateField(auto_now_add = True)
    like_by = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name = 'posts_liked', blank = True)
    
    def __str__(self) -> str:
        return self.title
    
        #اینجایک متد سیو اوردرایو کردیم
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)# اسلاگ روازروی عنوان میسازه
        super().save(*args, **kwargs)#اسلاگ ذخیره میشه
            
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete = models.CASCADE, related_name = 'comments')
    body = models.CharField(max_length = 100)
    created = models.DateTimeField(auto_now = True)
    posted_by = models.CharField(max_length = 100)
    
    class Meta:
        ordering = ['created']
        
    def __str__(self) -> str:
        return self.body