from django.db.models import F
from django.db import transaction
from rest_framework import mixins, viewsets
from rest_framework.exceptions import ValidationError
from master.models import Product
from .models import Sale
from .serializers import SaleSerializer
from accounts.permissions import IsSales
# Create your views here.

class SaleViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = [IsSales]

    queryset = Sale.objects.all(). order_by("-created_at")
    serializer_class = SaleSerializer
    @transaction.atomic
    def perform_create(self, serializer):
        quantity = serializer.validated_data["quantity"]
        product = Product.objects.select_for_update().get(
            pk=serializer.validated_data["product"].pk
        )
        if product.stock < quantity:
            raise ValidationError(
                {"quantity": f"Stok tidak cukup. Tersedia {product.stock}."}
            )
        serializer.save(unit_price=product.price)
        Product.objects.filter(pk=product.pk).update(stock=F("stock") - quantity)

