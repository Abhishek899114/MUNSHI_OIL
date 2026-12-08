from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import CustomerProfile, Product, Order, Enquiry

User = get_user_model()

class SignupSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=15)
    password = serializers.CharField(write_only=True, min_length=8)

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("This username is already taken.")
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        phone = validated_data.pop("phone")
        password = validated_data.pop("password")
        user = User.objects.create_user(password=password, **validated_data)
        CustomerProfile.objects.create(user=user, phone=phone)
        return user

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "description", "size_label", "net_weight", "price", "is_available"]

class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id", "product", "product_name", "customer_name", "phone", "email",
            "quantity", "delivery_address", "notes", "status", "created_at"
        ]
        read_only_fields = ["id", "status", "created_at"]

    def validate_quantity(self, value):
        if value < 1 or value > 500:
            raise serializers.ValidationError("Quantity must be between 1 and 500.")
        return value

    def validate_phone(self, value):
        cleaned = value.replace(" ", "").replace("-", "")
        if not cleaned.isdigit() or len(cleaned) < 10 or len(cleaned) > 15:
            raise serializers.ValidationError("Enter a valid phone number.")
        return cleaned

    def validate(self, attrs):
        if not attrs["product"].is_available:
            raise serializers.ValidationError({"product": "This product is currently unavailable."})
        return attrs

class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = ["id", "name", "contact", "message", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_message(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Please enter a little more detail.")
        return value.strip()
