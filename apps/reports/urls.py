from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('sales/', views.sales_report, name='sales'),
    path('inventory/', views.inventory_report, name='inventory'),
    path('customers/', views.customer_report, name='customers'),
    path('employees/', views.employee_report, name='employees'),
    path('reservations/', views.reservation_report, name='reservations'),
]
