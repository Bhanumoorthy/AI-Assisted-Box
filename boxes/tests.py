from decimal import Decimal
from django.test import TestCase
from .models import Order, OrderItem, Product, ShippingBox
from .services import product_fits, recommend_box


class BoxRecommendationTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Book", length_cm=10, width_cm=8, height_cm=2, weight_kg=0.5
        )
        self.order = Order.objects.create()

    def add_item(self, quantity=1):
        OrderItem.objects.create(order=self.order, product=self.product, quantity=quantity)

    def make_box(self, name, dims, max_weight, cost):
        return ShippingBox.objects.create(
            name=name, inner_length_cm=dims[0], inner_width_cm=dims[1],
            inner_height_cm=dims[2], max_weight_kg=max_weight, cost=cost
        )

    def test_selects_cheapest_box_that_fits(self):
        self.add_item()
        self.make_box("Large expensive", (20, 20, 20), 5, 20)
        cheapest = self.make_box("Small cheap", (10, 8, 2), 1, 5)
        self.assertEqual(recommend_box(self.order), cheapest)

    def test_dimensions_can_be_rotated(self):
        box = self.make_box("Rotated", (2, 10, 8), 1, 5)
        self.assertTrue(product_fits(self.product, box))

    def test_rejects_box_with_insufficient_weight_capacity(self):
        self.add_item()
        self.make_box("Too light", (20, 20, 20), Decimal("0.4"), 2)
        self.assertIsNone(recommend_box(self.order))

    def test_rejects_box_with_insufficient_dimensions(self):
        self.add_item()
        self.make_box("Too small", (9, 9, 9), 5, 2)
        self.assertIsNone(recommend_box(self.order))

    def test_multiple_quantity_counts_toward_weight_and_volume(self):
        self.add_item(quantity=3)
        self.make_box("Capacity for one", (20, 20, 20), 1, 2)
        self.assertIsNone(recommend_box(self.order))

    def test_empty_order_has_no_recommendation(self):
        self.make_box("Available", (20, 20, 20), 5, 2)
        self.assertIsNone(recommend_box(self.order))

    def test_homepage_redirects_to_admin(self):
        response = self.client.get("/")
        self.assertRedirects(response, "/admin/", fetch_redirect_response=False)
