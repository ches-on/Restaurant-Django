from django.contrib import admin
from .models import Customer, CustomerFeedback

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'loyalty_points', 'total_spent']
    search_fields = ['first_name', 'last_name', 'email', 'phone']

@admin.register(CustomerFeedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['customer', 'rating', 'created_at']
