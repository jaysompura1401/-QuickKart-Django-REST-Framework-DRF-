from django.db import models
from django.utils import timezone

class DeliveryAgent(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    vehicle_details = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class DeliveryOrder(models.Model):
    STATUS_CHOICES = [
        ("created","Created"),
        ("picked_up","Picked Up"),
        ("in_transit","In Transit"),
        ("delivered","Delivered"),
        ("cancelled","Cancelled"),
    ]
    sender = models.CharField(max_length=200)
    recipient = models.CharField(max_length=200)
    pickup_address = models.CharField(max_length=300)
    delivery_address = models.CharField(max_length=300)
    weight_kg = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    delivery_type = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="created")
    tracking_code = models.CharField(max_length=50, unique=True)
    agent = models.ForeignKey(DeliveryAgent, null=True, blank=True, on_delete=models.SET_NULL, related_name="orders")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tracking_code} - {self.recipient}"
