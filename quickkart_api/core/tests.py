from django.test import TestCase
from .models import DeliveryAgent, DeliveryOrder

class SmokeTest(TestCase):
    def test_create_agent_and_order(self):
        a = DeliveryAgent.objects.create(name="Test Agent", phone="123")
        o = DeliveryOrder.objects.create(sender="A", recipient="B", pickup_address="X", delivery_address="Y", weight_kg=1, tracking_code="T123")
        self.assertEqual(str(a), "Test Agent")
        self.assertIn("T123", str(o))
