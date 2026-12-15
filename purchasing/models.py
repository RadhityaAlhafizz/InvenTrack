from django.db import models
from django.core.validators import MinValueValidator
from master.models import Supplier, Product
# Create your models here.

class Purchase(models. Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    created_at = models.DateTimeField(auto_now_add=True)