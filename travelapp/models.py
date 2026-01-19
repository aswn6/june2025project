from django.db import models

# Create your models here.
class tripdb(models.Model):
    title=models.CharField(max_length=75,null=True,blank=True)
    destination=models.CharField(max_length=100,null=True,blank=True)
    price=models.CharField(max_length=50,null=True,blank=True)
    mode=models.CharField(max_length=50,null=True,blank=True)
    duration=models.CharField(max_length=75,null=True,blank=True)
    trip_date=models.CharField(max_length=75,null=True,blank=True)
    description=models.CharField(max_length=200,null=True,blank=True)
    trip_imgs=models.ImageField(upload_to="Trip images",null=True,blank=True)
