from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path('products/', include('products.urls')),
    path('', include('products.urls')),
]
