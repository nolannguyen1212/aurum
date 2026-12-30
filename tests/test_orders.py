from unittest.mock import patch

from menu.models import MenuItem, Order, OrderItem

from .base import AuthenticatedAPITestCase


class OrderItemOwnershipTests(AuthenticatedAPITestCase):
    def setUp(self):
        self.owner = self.create_user(username="owner", email="owner@example.com")
        self.other = self.create_user(username="other", email="other@example.com")
        self.menu_item = MenuItem.objects.create(name="Soup", price=10)
        self.order = Order.objects.create(user=self.owner, complete=False)
        self.order_item = OrderItem.objects.create(order=self.order, menu_item=self.menu_item, quantity=1)

    def test_other_user_cannot_update_item(self):
        self.authenticate(self.other)
        response = self.client.put("/api/order-items", {"id": str(self.order_item.id), "quantity": 9})
        self.assertEqual(response.status_code, 404)
        self.order_item.refresh_from_db()
        self.assertEqual(self.order_item.quantity, 1)

    def test_other_user_cannot_delete_item(self):
        self.authenticate(self.other)
        response = self.client.delete("/api/order-items", {"id": str(self.order_item.id)})
        self.assertEqual(response.status_code, 404)
        self.assertTrue(OrderItem.objects.filter(id=self.order_item.id).exists())

    def test_owner_can_update_item(self):
        self.authenticate(self.owner)
        response = self.client.put("/api/order-items", {"id": str(self.order_item.id), "quantity": 3})
        self.assertEqual(response.status_code, 200)
        self.order_item.refresh_from_db()
        self.assertEqual(self.order_item.quantity, 3)

    def test_negative_quantity_rejected(self):
        self.authenticate(self.owner)
        response = self.client.put("/api/order-items", {"id": str(self.order_item.id), "quantity": -2})
        self.assertEqual(response.status_code, 400)


class OrderCompletionTests(AuthenticatedAPITestCase):
    def setUp(self):
        self.user = self.create_user()
        self.authenticate(self.user)

    def test_cannot_complete_empty_order(self):
        Order.objects.create(user=self.user, complete=False)
        response = self.client.put("/api/orders")
        self.assertEqual(response.status_code, 400)

    def test_payment_rejects_empty_cart(self):
        order = Order.objects.create(user=self.user, complete=False)
        with patch("payment.views.stripe.PaymentIntent.create") as create:
            response = self.client.post("/api/payment/create-checkout-session", {"order_id": str(order.id)})
        self.assertEqual(response.status_code, 400)
        create.assert_not_called()
