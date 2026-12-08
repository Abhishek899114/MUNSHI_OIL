from django.urls import path
from . import views

urlpatterns = [
    path("csrf/", views.csrf_token, name="csrf"),
    path("auth/signup/", views.signup, name="signup"),
    path("auth/login/", views.customer_login, name="login"),
    path("auth/logout/", views.customer_logout, name="logout"),
    path("auth/me/", views.me, name="me"),
    path("products/", views.ProductListView.as_view(), name="products"),
    path("orders/", views.OrderCreateView.as_view(), name="orders"),
    path("orders/mine/", views.MyOrdersView.as_view(), name="my-orders"),
    path("enquiries/", views.EnquiryCreateView.as_view(), name="enquiries"),
    path("admin/dashboard/", views.admin_dashboard, name="admin-dashboard"),
]
