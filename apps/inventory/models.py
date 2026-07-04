from django.db import models

class InventoryItem(models.Model):
    UNIT_CHOICES = [
        ('KG', 'Kilogram'), ('G', 'Gram'), ('L', 'Litre'), ('ML', 'Millilitre'),
        ('PCS', 'Pieces'), ('BOX', 'Box'), ('PKT', 'Packet'), ('BTL', 'Bottle'),
    ]
    sku = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=12, decimal_places=3, default=0)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='KG')
    reorder_level = models.DecimalField(max_digits=12, decimal_places=3, default=0)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    expiry_date = models.DateField(null=True, blank=True)
    branch = models.ForeignKey('branches.Branch', on_delete=models.CASCADE, related_name='inventory')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.sku})"

    @property
    def is_low_stock(self):
        return self.quantity <= self.reorder_level

class InventoryTransaction(models.Model):
    TYPE_CHOICES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('TRANSFER', 'Transfer'),
        ('ADJUSTMENT', 'Adjustment'),
        ('WASTE', 'Waste'),
    ]
    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=12, decimal_places=3)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.transaction_type in ['IN']:
            self.item.quantity += self.quantity
        elif self.transaction_type in ['OUT', 'WASTE']:
            self.item.quantity -= self.quantity
        elif self.transaction_type == 'ADJUSTMENT':
            self.item.quantity = self.quantity
        self.item.save()

    def __str__(self):
        return f"{self.get_transaction_type_display()} — {self.item.name} ({self.quantity})"
