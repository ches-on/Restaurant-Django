from django.db import models

class MenuCategory(models.Model):
    CATEGORY_CHOICES = [
        ('STARTERS', 'Starters'),
        ('MAIN', 'Main Courses'),
        ('DESSERTS', 'Desserts'),
        ('DRINKS', 'Drinks'),
        ('SPECIALS', 'Specials'),
    ]
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'menu categories'
        ordering = ['sort_order', 'name']

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    preparation_time = models.PositiveIntegerField(default=15, help_text='minutes')
    calories = models.PositiveIntegerField(null=True, blank=True)
    allergens = models.TextField(blank=True, help_text='Comma-separated allergens')
    image = models.ImageField(upload_to='menu/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"

    @property
    def profit_margin(self):
        if self.price > 0:
            return round(((self.price - self.cost) / self.price) * 100, 1)
        return 0
