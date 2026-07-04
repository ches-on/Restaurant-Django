from django.urls import path
from . import views

app_name = 'delivery'

urlpatterns = [
    path('', views.delivery_list, name='list'),
    path('<int:pk>/assign/', views.assign_rider, name='assign'),
    path('<int:pk>/status/', views.update_status, name='status'),
]
