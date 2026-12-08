from django.contrib import admin
from .models import CustomerProfile, Product, Order, Enquiry

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "size_label", "price", "is_available", "created_at")
    list_filter = ("is_available",)
    search_fields = ("name",)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_name", "phone", "product", "quantity", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("customer_name", "phone", "email")
    readonly_fields = ("created_at",)

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "contact", "is_resolved", "created_at")
    list_filter = ("is_resolved", "created_at")
    search_fields = ("name", "contact", "message")

@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "created_at")
    search_fields = ("user__username", "user__email", "phone")
