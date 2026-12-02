from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Delegate everything else to the accounts app
    path("", include("accounts.urls")),
]