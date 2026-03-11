from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from ckeditor.fields import RichTextField


class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    author = models.CharField(max_length=100)
    content = RichTextField()  
    image = models.ImageField(upload_to='blog_images/')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Blog, self).save(*args, **kwargs)

    def get_image(self):
        if self.image:
            return self.image.url
        return ''


# Create your models here.
class Industry(models.Model):
    title = models.CharField(max_length=255)
    description1 = models.TextField()
    bullet1 = models.CharField(max_length=255)
    bullet2 = models.CharField(max_length=255)
    bullet3 = models.CharField(max_length=255)
    description2 = models.TextField(null=True)
    image = models.ImageField(upload_to='industry_images/')

    def __str__(self):
        return self.title