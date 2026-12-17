from django.contrib import admin
from .models import Product, StockMovement, Sale


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "category", "quantity", "selling_price", "reorder_level")
    search_fields = ("name", "sku", "category")
    list_filter = ("category",)


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("product", "movement_type", "quantity", "created_by", "created_at")
    list_filter = ("movement_type", "created_at")


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ("product", "quantity", "total_amount", "customer_name", "sold_by", "sold_at")
    list_filter = ("sold_at",)
