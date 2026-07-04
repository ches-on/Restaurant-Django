from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('SUPER_ADMIN', 'Super Admin'),
        ('MANAGER', 'Manager'),
        ('CASHIER', 'Cashier'),
        ('WAITER', 'Waiter'),
        ('CHEF', 'Chef'),
        ('INVENTORY_MANAGER', 'Inventory Manager'),
        ('DELIVERY_RIDER', 'Delivery Rider'),
    ]
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, default='WAITER')
    phone = models.CharField(max_length=20, blank=True)
    employee_number = models.CharField(max_length=20, blank=True, unique=True, null=True)
    branch = models.ForeignKey('branches.Branch', on_delete=models.SET_NULL, null=True, blank=True, related_name='staff')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'accounts_user'

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_super_admin(self):
        return self.role == 'SUPER_ADMIN'

    @property
    def is_manager(self):
        return self.role in ['SUPER_ADMIN', 'MANAGER']

    @property
    def can_manage_orders(self):
        return self.role in ['SUPER_ADMIN', 'MANAGER', 'CASHIER', 'WAITER']

    @property
    def can_manage_inventory(self):
        return self.role in ['SUPER_ADMIN', 'MANAGER', 'INVENTORY_MANAGER']
