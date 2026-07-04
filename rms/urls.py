from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls')),
    path('dashboard/', include('apps.dashboard.urls')),
    path('branches/', include('apps.branches.urls')),
    path('tables/', include('apps.tables.urls')),
    path('reservations/', include('apps.reservations.urls')),
    path('customers/', include('apps.customers.urls')),
    path('menu/', include('apps.menu.urls')),
    path('orders/', include('apps.orders.urls')),
    path('kitchen/', include('apps.kitchen.urls')),
    path('inventory/', include('apps.inventory.urls')),
    path('suppliers/', include('apps.suppliers.urls')),
    path('employees/', include('apps.employees.urls')),
    path('delivery/', include('apps.delivery.urls')),
    path('reports/', include('apps.reports.urls')),
    path('', RedirectView.as_view(url='/dashboard/', permanent=False)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
