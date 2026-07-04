from django import forms
from django.utils.text import slugify
from .models import MenuCategory, MenuItem

class MenuCategoryForm(forms.ModelForm):
    class Meta:
        model = MenuCategory
        fields = ['name', 'description', 'sort_order', 'is_active']

    def save(self, commit=True):
        instance = super().save(commit=False)
        if not instance.slug:
            instance.slug = slugify(instance.name)
        if commit:
            instance.save()
        return instance

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['category', 'name', 'description', 'price', 'cost', 'preparation_time', 'calories', 'allergens', 'image', 'is_active', 'is_available']
