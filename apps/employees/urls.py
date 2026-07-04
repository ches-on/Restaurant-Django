from django.urls import path
from . import views

app_name = 'employees'

urlpatterns = [
    path('', views.employee_list, name='list'),
    path('<int:pk>/', views.employee_detail, name='detail'),
    path('attendance/', views.record_attendance, name='attendance'),
    path('schedule/', views.schedule_view, name='schedule'),
    path('leave/request/', views.leave_request, name='leave_request'),
    path('leave/my/', views.my_leaves, name='my_leaves'),
    path('leave/<int:pk>/approve/', views.approve_leave, name='approve_leave'),
]
