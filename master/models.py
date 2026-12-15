from django.db import models

# Create your models here.
class Product(models. Model):
    sku = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class Supplier(models. Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=20, blank=True)
    def __str__(self):
        return self.name

class Customer(models. Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=20, blank=True)
    def __str__(self):
        return self.name