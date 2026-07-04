from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.inventory_list, name='list'),
    path('create/', views.item_create, name='create'),
    path('<int:pk>/edit/', views.item_edit, name='edit'),
    path('<int:pk>/transaction/', views.transaction_create, name='transaction'),
    path('<int:pk>/history/', views.transaction_history, name='history'),
]
