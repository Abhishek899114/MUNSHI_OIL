from django.contrib.auth import authenticate, login, logout
from django.db.models import Count
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Product, Order, Enquiry
from .serializers import SignupSerializer, ProductSerializer, OrderSerializer, EnquirySerializer
from .permissions import IsStaffUser
from .notifications import notify_new_order, notify_new_enquiry

@ensure_csrf_cookie
@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def csrf_token(request):
    return Response({"csrfToken": get_token(request)})

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    login(request, user, backend="django.contrib.auth.backends.ModelBackend")
    return Response({"message": "Account created successfully.", "username": user.username}, status=status.HTTP_201_CREATED)

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def customer_login(request):
    username = request.data.get("username", "").strip()
    password = request.data.get("password", "")
    user = authenticate(request, username=username, password=password)
    if not user:
        return Response({"detail": "Invalid username or password."}, status=status.HTTP_400_BAD_REQUEST)
    if not user.is_active:
        return Response({"detail": "This account is inactive."}, status=status.HTTP_403_FORBIDDEN)
    login(request, user)
    return Response({"message": "Login successful.", "username": user.username})

@api_view(["POST"])
def customer_logout(request):
    logout(request)
    return Response({"message": "Logged out successfully."})

@api_view(["GET"])
def me(request):
    if not request.user.is_authenticated:
        return Response({"authenticated": False})
    profile = getattr(request.user, "customer_profile", None)
    return Response({
        "authenticated": True,
        "username": request.user.username,
        "first_name": request.user.first_name,
        "email": request.user.email,
        "phone": profile.phone if profile else "",
    })

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.filter(is_available=True).order_by("id")
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        customer = self.request.user if self.request.user.is_authenticated else None
        order = serializer.save(customer=customer)
        notify_new_order(order)

class MyOrdersView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user).select_related("product").order_by("-created_at")

class EnquiryCreateView(generics.CreateAPIView):
    serializer_class = EnquirySerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        enquiry = serializer.save()
        notify_new_enquiry(enquiry)

@api_view(["GET"])
@permission_classes([IsStaffUser])
def admin_dashboard(request):
    return Response({
        "total_orders": Order.objects.count(),
        "new_orders": Order.objects.filter(status="new").count(),
        "total_customers": __import__("django.contrib.auth", fromlist=["get_user_model"]).get_user_model().objects.filter(is_staff=False).count(),
        "open_enquiries": Enquiry.objects.filter(is_resolved=False).count(),
        "orders_by_status": list(Order.objects.values("status").annotate(total=Count("id")).order_by("status")),
        "recent_orders": OrderSerializer(
            Order.objects.select_related("product").order_by("-created_at")[:10], many=True
        ).data,
    })
