from rest_framework.test import APITestCase

from accounts.models import User
from master.models import Customer, Product


class SaleTests(APITestCase):
    def setUp(self):
        self.sales = User.objects.create_user("sales2", role="sales")
        self.gudang = User.objects.create_user("gudang2", role="gudang")
        self.customer = Customer.objects.create(name="Ridwan")
        self.product = Product.objects.create(
            sku="KB-001", name="Keyboard", price=150000, stock=10
        )

    def post_sale(self, quantity):
        return self.client.post(
            "/api/sales/",
            {"customer": self.customer.id, "product": self.product.id, "quantity": quantity},
            format="json",
        )

    def test_sale_reduces_stock_and_saves_price(self):
        self.client.force_authenticate(self.sales)
        res = self.post_sale(3)
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["unit_price"], 150000)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 7)

    def test_sale_rejected_when_stock_not_enough(self):
        self.client.force_authenticate(self.sales)
        res = self.post_sale(100)
        self.assertEqual(res.status_code, 400)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 10)

    def test_gudang_cannot_sell(self):
        self.client.force_authenticate(self.gudang)
        res = self.post_sale(1)
        self.assertEqual(res.status_code, 403)