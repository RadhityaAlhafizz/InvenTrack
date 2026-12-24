from rest_framework.test import APITestCase

from accounts.models import User
from master.models import Product, Supplier

class PurchaseTests(APITestCase):
    def setUp(self):
        self.gudang = User.objects.create_user("gudang2", role="gudang")
        self.sales = User.objects.create_user("sales2", role="sales")
        self.supplier = Supplier.objects.create(name="PT Mundur")
        self.product = Product.objects.create(sku="KB-001", name="Keyboard", price=150000)
    
    def post_purchase(self, quantity):
        return self.client.post(
            "/api/purchases/",
            {"supplier": self.supplier.id, "product": self.product.id, "quantity": quantity},
            format="json",
        )

    def test_purchase_increases_stock(self):
        self.client.force_authenticate(self.gudang)
        res = self.post_purchase(10)
        self.assertEqual(res.status_code, 201)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 10)

    def test_purchase_rejects_zero_quantity(self):
        self.client.force_authenticate(self.gudang)
        res = self.post_purchase(0)
        self.assertEqual(res.status_code, 400)

    def test_sales_role_cannot_purchase(self):
        self.client.force_authenticate(self.sales)
        res = self.post_purchase(5)
        self.assertEqual(res.status_code, 403)

    def test_requires_login(self):
        res = self.post_purchase(5)
        self.assertEqual(res.status_code, 401)