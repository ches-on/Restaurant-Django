from django.urls import path
from . import views

app_name = 'kitchen'

urlpatterns = [
    path('', views.kds_view, name='kds'),
    path('tickets/', views.ticket_list, name='ticket_list'),
    path('tickets/<int:pk>/update/', views.update_ticket, name='update_ticket'),
]
