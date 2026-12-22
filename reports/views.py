from django.db.models import F, Sum
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.permissions import IsAdmin
from master.models import Product
from purchasing.models import Purchase
from sales.models import Sale

class StockReportView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        products = Product.objects.order_by("name")
        max_stock = request.query_params.get("max")
        if max_stock:
            products = products.filter(stock__lte=max_stock)
        return Response(list(products.values("id", "sku", "name", "stock")))
    
class SummaryReportView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        purchases = Purchase.objects.all()
        sales = Sale.objects.all()

        start = request.query_params.get("start")
        end = request.query_params.get("end")
        if start:
            purchases = purchases.filter(created_at__date__gte=start)
            sales = sales.filter(created_at__date__gte=start)
        if end:
            purchases = purchases.filter(created_at__date__lte=end)
            sales = sales.filter(created_at__date__lte=end)

        return Response({
            "total_purchase_qty": purchases.aggregate(t=Sum("quantity"))["t"] or 0,
            "total_sales_qty": sales.aggregate(t=Sum("quantity"))["t"] or 0,
            "total_revenue": sales.aggregate(
                t=Sum(F("quantity") * F("unit_price"))
            )["t"] or 0,
        })