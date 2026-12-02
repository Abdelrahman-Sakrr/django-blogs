from django.db import models

# Create your models here.

class Blogs (models.Model):
	title=models.CharField(max_length=50)
	description=models.CharField(max_length=200)
	rating=models.IntegerField()

