from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import ProductForm, StockMovementForm, SaleForm
from .models import Product, StockMovement, Sale


@login_required
def dashboard(request):
    products = Product.objects.all()
    inventory_value = products.aggregate(
        total=Sum(ExpressionWrapper(F("cost_price") * F("quantity"), output_field=DecimalField(max_digits=14, decimal_places=2)))
    )["total"] or Decimal("0.00")
    month_start = timezone.localdate().replace(day=1)
    monthly_sales = Sale.objects.filter(sold_at__date__gte=month_start).aggregate(total=Sum("total_amount"))["total"] or Decimal("0.00")
    context = {
        "product_count": products.count(),
        "total_units": products.aggregate(total=Sum("quantity"))["total"] or 0,
        "inventory_value": inventory_value,
        "low_stock_count": products.filter(quantity__lte=F("reorder_level")).count(),
        "monthly_sales": monthly_sales,
        "low_stock_products": products.filter(quantity__lte=F("reorder_level"))[:6],
        "recent_sales": Sale.objects.select_related("product", "sold_by")[:6],
    }
    return render(request, "inventory/dashboard.html", context)


@login_required
def product_list(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if query:
        from django.db.models import Q
        products = products.filter(Q(name__icontains=query) | Q(sku__icontains=query) | Q(category__icontains=query))
    return render(request, "inventory/product_list.html", {"products": products, "query": query})


@login_required
def product_create(request):
    form = ProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        product = form.save()
        if product.quantity:
            StockMovement.objects.create(product=product, movement_type="IN", quantity=product.quantity, note="Opening stock", created_by=request.user)
        messages.success(request, "Product created successfully.")
        return redirect("product_list")
    return render(request, "inventory/product_form.html", {"form": form, "title": "Add product"})


@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Product updated successfully.")
        return redirect("product_list")
    return render(request, "inventory/product_form.html", {"form": form, "title": "Edit product"})


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted.")
        return redirect("product_list")
    return render(request, "inventory/product_confirm_delete.html", {"product": product})


@login_required
def stock_movement(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = StockMovementForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        movement_type = form.cleaned_data["movement_type"]
        quantity = form.cleaned_data["quantity"]
        with transaction.atomic():
            locked = Product.objects.select_for_update().get(pk=product.pk)
            if movement_type == "OUT" and quantity > locked.quantity:
                form.add_error("quantity", "Not enough stock available.")
            else:
                locked.quantity = locked.quantity + quantity if movement_type == "IN" else locked.quantity - quantity
                locked.save(update_fields=["quantity", "updated_at"])
                StockMovement.objects.create(
                    product=locked, movement_type=movement_type, quantity=quantity,
                    note=form.cleaned_data["note"], created_by=request.user
                )
                messages.success(request, "Stock movement recorded.")
                return redirect("product_list")
    return render(request, "inventory/stock_form.html", {"form": form, "product": product})


@login_required
def record_sale(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = SaleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        quantity = form.cleaned_data["quantity"]
        with transaction.atomic():
            locked = Product.objects.select_for_update().get(pk=product.pk)
            if quantity > locked.quantity:
                form.add_error("quantity", "Not enough stock available.")
            else:
                total = locked.selling_price * quantity
                Sale.objects.create(
                    product=locked, quantity=quantity, unit_price=locked.selling_price,
                    total_amount=total, customer_name=form.cleaned_data["customer_name"],
                    sold_by=request.user
                )
                locked.quantity -= quantity
                locked.save(update_fields=["quantity", "updated_at"])
                StockMovement.objects.create(product=locked, movement_type="OUT", quantity=quantity, note="Sale", created_by=request.user)
                messages.success(request, f"Sale recorded. Total: ₹{total}")
                return redirect("sales_list")
    return render(request, "inventory/sale_form.html", {"form": form, "product": product})


@login_required
def sales_list(request):
    sales = Sale.objects.select_related("product", "sold_by")
    total = sales.aggregate(value=Sum("total_amount"))["value"] or Decimal("0.00")
    return render(request, "inventory/sales_list.html", {"sales": sales[:100], "total": total})


@login_required
def movement_list(request):
    movements = StockMovement.objects.select_related("product", "created_by")[:100]
    return render(request, "inventory/movement_list.html", {"movements": movements})
