from django.db import transaction
from django.db.models import F
from rest_framework import mixins, viewsets
from master.models import Product
from .models import Purchase
from .serializers import PurchaseSerializer
from accounts.permissions import IsGudang

class PurchaseViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = [IsGudang]
    
    queryset = Purchase.objects.all().order_by("-created_at")
    serializer_class = PurchaseSerializer

    @transaction.atomic
    def perform_create(self, serializer):
        purchase = serializer.save()
        Product.objects.filter(pk=purchase.product_id).update(
            stock=F("stock") + purchase.quantity
        )