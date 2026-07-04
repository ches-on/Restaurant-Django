from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.reservation_list, name='list'),
    path('today/', views.today_view, name='today'),
    path('create/', views.reservation_create, name='create'),
    path('<int:pk>/edit/', views.reservation_edit, name='edit'),
    path('<int:pk>/cancel/', views.reservation_cancel, name='cancel'),
]
