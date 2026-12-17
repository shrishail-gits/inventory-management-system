from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "sku", "category", "description", "cost_price", "selling_price", "quantity", "reorder_level"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "cost_price": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "selling_price": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "quantity": forms.NumberInput(attrs={"min": "0"}),
            "reorder_level": forms.NumberInput(attrs={"min": "0"}),
        }


class StockMovementForm(forms.Form):
    movement_type = forms.ChoiceField(choices=[("IN", "Stock in"), ("OUT", "Stock out")])
    quantity = forms.IntegerField(min_value=1)
    note = forms.CharField(max_length=255, required=False)


class SaleForm(forms.Form):
    quantity = forms.IntegerField(min_value=1)
    customer_name = forms.CharField(max_length=120, required=False)
