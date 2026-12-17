from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("add/", views.product_create, name="product_create"),
    path("<int:pk>/edit/", views.product_update, name="product_update"),
    path("<int:pk>/delete/", views.product_delete, name="product_delete"),
    path("<int:pk>/stock/", views.stock_movement, name="stock_movement"),
    path("<int:pk>/sell/", views.record_sale, name="record_sale"),
    path("sales/", views.sales_list, name="sales_list"),
    path("movements/", views.movement_list, name="movement_list"),
]
