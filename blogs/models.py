from django.db import models

# Create your models here.

class Blog(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.title} - {self.id}"

class AreaBlog(models.Model):
    name_area = models.CharField(max_length=110)
    story_area = models.TextField()
    plaice_area = models.TextField()

    def __str__(self):
        return f"{self.name_area} - {self.id}"


class CityBlog(models.Model):
    name_city = models.TextField(max_length=95)
    story_city = models.TextField()


    def __str__(self):
        return f"{self.name_city}-{self.id}"











































































