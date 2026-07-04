from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.order_list, name='list'),
    path('pos/', views.pos_view, name='pos'),
    path('create/', views.create_order, name='create'),
    path('<int:pk>/', views.order_detail, name='detail'),
    path('<int:pk>/payment/', views.process_payment, name='payment'),
    path('<int:pk>/receipt/', views.order_receipt, name='receipt'),
    path('<int:pk>/status/', views.update_order_status, name='update_status'),
]
