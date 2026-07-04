from django.db import models
from django.core.exceptions import ValidationError

class Reservation(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('SEATED', 'Seated'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('NO_SHOW', 'No Show'),
        ('WAITLIST', 'Waitlist'),
    ]
    customer = models.ForeignKey('customers.Customer', on_delete=models.CASCADE, related_name='reservations')
    table = models.ForeignKey('tables.Table', on_delete=models.SET_NULL, null=True, blank=True, related_name='reservations')
    branch = models.ForeignKey('branches.Branch', on_delete=models.CASCADE, related_name='reservations')
    date = models.DateField()
    time = models.TimeField()
    guests = models.PositiveIntegerField(default=2)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)

    class Meta:
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.customer} — {self.date} {self.time} ({self.guests} guests)"

    def clean(self):
        if self.table and self.date and self.time:
            conflict = Reservation.objects.filter(
                table=self.table,
                date=self.date,
                status__in=['PENDING', 'CONFIRMED', 'SEATED']
            ).exclude(pk=self.pk)
            if conflict.exists():
                raise ValidationError('This table already has a reservation at this time.')
