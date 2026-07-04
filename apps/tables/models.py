from django.db import models

class Table(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('OCCUPIED', 'Occupied'),
        ('RESERVED', 'Reserved'),
        ('CLEANING', 'Cleaning'),
    ]
    number = models.CharField(max_length=10)
    capacity = models.PositiveIntegerField(default=4)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')
    branch = models.ForeignKey('branches.Branch', on_delete=models.CASCADE, related_name='tables')
    floor = models.PositiveIntegerField(default=1)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ['number', 'branch']
        ordering = ['branch', 'floor', 'number']

    def __str__(self):
        return f"Table {self.number} ({self.branch.name})"
