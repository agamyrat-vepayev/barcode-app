from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("<int:logicalref>/", views.product_detail, name="product_detail"),
    path('<int:logicalref>/parameter/', views.product_parameter, name='product_parameter'),
]
