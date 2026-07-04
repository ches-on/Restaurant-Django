from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.branches.models import Branch
from apps.menu.models import MenuCategory, MenuItem
from apps.tables.models import Table
from apps.customers.models import Customer
from apps.inventory.models import InventoryItem

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed initial demo data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')

        # Branch
        branch, _ = Branch.objects.get_or_create(
            name='Main Branch',
            defaults={'address': '123 Main Street', 'city': 'Nairobi', 'country': 'Kenya', 'phone': '+254700000000', 'email': 'main@restaurant.com', 'opening_hours': 'Mon-Sun 8AM - 10PM'}
        )
        self.stdout.write(f'  Branch: {branch.name}')

        # Superadmin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin', email='admin@restaurant.com', password='admin123',
                first_name='Super', last_name='Admin', role='SUPER_ADMIN', branch=branch
            )
            self.stdout.write('  User: admin / admin123 (SUPER_ADMIN)')

        # More users
        for username, role, fname, lname in [
            ('manager1', 'MANAGER', 'James', 'Mwangi'),
            ('cashier1', 'CASHIER', 'Grace', 'Wanjiku'),
            ('waiter1', 'WAITER', 'Peter', 'Kamau'),
            ('chef1', 'CHEF', 'Mary', 'Achieng'),
        ]:
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(
                    username=username, password='pass123', role=role,
                    first_name=fname, last_name=lname, branch=branch
                )

        # Tables
        for num in ['1', '2', '3', '4', '5', '6', '7', '8']:
            Table.objects.get_or_create(number=num, branch=branch, defaults={'capacity': 4, 'floor': 1})
        for num in ['9', '10', '11', '12']:
            Table.objects.get_or_create(number=num, branch=branch, defaults={'capacity': 6, 'floor': 2})
        self.stdout.write('  Tables created')

        # Menu categories and items
        cats = {
            'Starters': [('Chicken Wings', 8.99, 3.50, 15, 280), ('Spring Rolls', 6.99, 2.50, 10, 180), ('Garlic Bread', 4.99, 1.50, 8, 220)],
            'Main Courses': [('Grilled Chicken', 18.99, 7.00, 25, 450), ('Beef Steak', 24.99, 10.00, 30, 580), ('Fish & Chips', 16.99, 6.50, 20, 520), ('Pasta Carbonara', 14.99, 4.50, 18, 620)],
            'Desserts': [('Chocolate Cake', 7.99, 2.50, 10, 380), ('Ice Cream', 5.99, 1.50, 5, 250)],
            'Drinks': [('Fresh Juice', 4.99, 1.00, 5, 120), ('Soda', 2.99, 0.50, 2, 150), ('Coffee', 3.99, 0.80, 3, 80), ('Beer', 5.99, 2.00, 2, 150)],
            'Specials': [('Chef Special Platter', 32.99, 12.00, 35, 750)],
        }
        from django.utils.text import slugify
        for cat_name, items in cats.items():
            cat, _ = MenuCategory.objects.get_or_create(name=cat_name, defaults={'slug': slugify(cat_name), 'sort_order': list(cats.keys()).index(cat_name)})
            for name, price, cost, prep, cal in items:
                MenuItem.objects.get_or_create(name=name, category=cat, defaults={'price': price, 'cost': cost, 'preparation_time': prep, 'calories': cal})
        self.stdout.write('  Menu created')

        # Inventory
        inventory_items = [
            ('CHK-001', 'Chicken Breast', 50, 'KG', 10, 5.00),
            ('BEF-001', 'Beef Tenderloin', 30, 'KG', 8, 15.00),
            ('FSH-001', 'Fresh Fish', 20, 'KG', 5, 8.00),
            ('TOM-001', 'Tomatoes', 25, 'KG', 10, 1.50),
            ('OIL-001', 'Cooking Oil', 10, 'L', 3, 2.50),
            ('FLR-001', 'Flour', 20, 'KG', 5, 1.00),
            ('SGR-001', 'Sugar', 15, 'KG', 5, 0.80),
        ]
        for sku, name, qty, unit, reorder, cost in inventory_items:
            InventoryItem.objects.get_or_create(sku=sku, defaults={'name': name, 'quantity': qty, 'unit': unit, 'reorder_level': reorder, 'cost_price': cost, 'branch': branch})
        self.stdout.write('  Inventory seeded')

        # Customers
        for fn, ln, phone in [('Alice', 'Wambui', '+254711111111'), ('Bob', 'Otieno', '+254722222222'), ('Carol', 'Njeri', '+254733333333')]:
            Customer.objects.get_or_create(phone=phone, defaults={'first_name': fn, 'last_name': ln, 'loyalty_points': 100})
        self.stdout.write('  Customers seeded')

        self.stdout.write(self.style.SUCCESS('Done! Login: admin / admin123'))
