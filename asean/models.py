from django.db import models

class Asean(models.Model):
    Country = models.CharField(max_length=255)
    Capital = models.CharField(max_length=255)
    image_url = models.CharField(max_length=2083)
