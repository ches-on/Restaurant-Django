from django.db import models
from django.utils import timezone

class KitchenTicket(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('PREPARING', 'Preparing'),
        ('READY', 'Ready'),
        ('SERVED', 'Served'),
    ]
    STATION_CHOICES = [
        ('GRILL', 'Grill'),
        ('MAIN', 'Main Kitchen'),
        ('BAR', 'Bar'),
        ('DESSERT', 'Dessert'),
    ]
    PRIORITY_CHOICES = [
        (1, 'Low'),
        (2, 'Normal'),
        (3, 'High'),
        (4, 'Urgent'),
    ]
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='kitchen_tickets')
    order_item = models.ForeignKey('orders.OrderItem', on_delete=models.CASCADE, related_name='kitchen_ticket', null=True, blank=True)
    station = models.CharField(max_length=20, choices=STATION_CHOICES, default='MAIN')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    priority = models.PositiveSmallIntegerField(choices=PRIORITY_CHOICES, default=2)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    ready_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-priority', 'created_at']

    def __str__(self):
        return f"Ticket #{self.pk} — {self.order.order_number} [{self.station}]"

    def accept(self):
        self.status = 'ACCEPTED'
        self.accepted_at = timezone.now()
        self.save()

    def mark_ready(self):
        self.status = 'READY'
        self.ready_at = timezone.now()
        self.save()

    @property
    def elapsed_minutes(self):
        if self.accepted_at:
            delta = timezone.now() - self.accepted_at
            return int(delta.total_seconds() / 60)
        return 0
