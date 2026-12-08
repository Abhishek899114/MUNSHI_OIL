from django.conf import settings
from django.db import models
from django.utils import timezone

class CustomerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="customer_profile")
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Product(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    size_label = models.CharField(max_length=40, default="1 Litre")
    net_weight = models.CharField(max_length=40, default="910g")
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.size_label})"

class Order(models.Model):
    STATUS_CHOICES = [
        ("new", "New"),
        ("confirmed", "Confirmed"),
        ("processing", "Processing"),
        ("shipped", "Shipped"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="oil_orders")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="orders")
    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    quantity = models.PositiveIntegerField(default=1)
    delivery_address = models.TextField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.pk} - {self.customer_name}"

class Enquiry(models.Model):
    name = models.CharField(max_length=120)
    contact = models.CharField(max_length=120)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.created_at:%d-%m-%Y}"
