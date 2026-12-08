from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include

def api_home(request):
    return JsonResponse({
        "project": "Munshi Oil Business Backend",
        "message": "Backend is running.",
        "api": "/api/",
        "admin": "/admin/",
    })

urlpatterns = [
    path("", api_home, name="api-home"),
    path("admin/", admin.site.urls),
    path("api/", include("store.urls")),
]
