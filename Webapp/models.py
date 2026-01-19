from django.db import models

# Create your models here.
class registrationDb(models.Model):
    username=models.CharField(max_length=50,null=True,blank=True)
    email=models.EmailField(null=True,blank=True)
    password=models.CharField(max_length=25,null=True,blank=True)
    confirm_pass=models.CharField(max_length=25,null=True,blank=True)

class contactusdb(models.Model):
    Name=models.CharField(max_length=50,null=True,blank=True)
    Email=models.EmailField(max_length=100,null=True,blank=True)
    Subject=models.CharField(max_length=100,null=True,blank=True)
    Message=models.CharField(max_length=250,null=True,blank=True)

class cartdb(models.Model):
    people = models.IntegerField(null=True, blank=True)
    total_price = models.IntegerField(null=True, blank=True)
    trip_title = models.CharField(max_length=100, null=True, blank=True)
    price = models.CharField(max_length=100, null=True, blank=True)
    c_username = models.CharField(max_length=100, null=True, blank=True)
    cart_img = models.ImageField(upload_to="Cart imgs", null=True, blank=True)

class ordersdb(models.Model):
    fullname=models.CharField(max_length=75,null=True,blank=True)
    email=models.EmailField(max_length=75,null=True,blank=True)
    ph_num=models.IntegerField(null=True,blank=True)
    city=models.CharField(max_length=75,null=True,blank=True)
    zip_code=models.IntegerField(null=True,blank=True)
    payment_mode=models.CharField(max_length=50,null=True,blank=True)
    t_price=models.IntegerField(null=True,blank=True)