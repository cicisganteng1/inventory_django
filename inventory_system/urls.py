from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # semua routing ada di app inventory
    path('', include('inventory.urls')),
]
