from django.contrib import admin
from django.urls import include, path

from restaurant import views

urlpatterns = [
    path("", views.index, name="home"),
    path("admin/", admin.site.urls),
    path("restaurant/", include("restaurant.urls")),
    path("auth/", include("djoser.urls")),
    path("auth/", include("djoser.urls.authtoken")),
]
