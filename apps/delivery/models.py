from django.db import models

class DeliveryZone(models.Model):
    name = models.CharField(max_length=100)
    branch = models.ForeignKey('branches.Branch', on_delete=models.CASCADE, related_name='delivery_zones')
    delivery_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    estimated_minutes = models.PositiveIntegerField(default=30)

    def __str__(self):
        return f"{self.name} — {self.branch.name}"

class Delivery(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ASSIGNED', 'Assigned'),
        ('PICKED_UP', 'Picked Up'),
        ('IN_TRANSIT', 'In Transit'),
        ('DELIVERED', 'Delivered'),
        ('FAILED', 'Failed'),
    ]
    order = models.OneToOneField('orders.Order', on_delete=models.CASCADE, related_name='delivery')
    rider = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries', limit_choices_to={'role': 'DELIVERY_RIDER'})
    zone = models.ForeignKey(DeliveryZone, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    delivery_address = models.TextField()
    delivery_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    assigned_at = models.DateTimeField(null=True, blank=True)
    picked_up_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Delivery #{self.pk} — {self.order.order_number}"
