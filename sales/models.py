from django.db import models
from django.core.validators import MinValueValidator
from master.models import Product, Customer
# Create your models here.

class Sale(models. Model):
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    unit_price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)