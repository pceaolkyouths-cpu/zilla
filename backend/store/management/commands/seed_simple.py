"""Simple seed command without image dependencies."""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from decimal import Decimal
from django.utils.text import slugify
from store.models import Category, Brand, Product, ProductVariant

class Command(BaseCommand):
    help = 'Seed the database with sample Kahuratek product data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.HTTP_INFO('Seeding Kahuratek data...\n'))

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@Kahuratek.ke',
                password='admin1234',
                first_name='Admin',
                last_name='Kahuratek',
            )
            self.stdout.write('  ✓ Superuser created')

        # Create categories
        cat_data = [
            ('Phones', 'bi-phone-fill'),
            ('Laptops', 'bi-laptop-fill'),
            ('Tablets', 'bi-tablet-landscape'),
            ('Accessories', 'bi-headphones'),
            ('Audio', 'bi-speaker-fill'),
        ]
        categories = {}
        for name, icon in cat_data:
            cat, _ = Category.objects.get_or_create(
                slug=slugify(name),
                defaults={'name': name, 'icon': icon, 'is_featured': True}
            )
            categories[name] = cat
        self.stdout.write('  ✓ Categories created')

        # Create brands
        brand_names = ['Samsung', 'Apple', 'Xiaomi', 'Tecno', 'Infinix', 'HP', 'Lenovo', 'JBL']
        brands = {}
        for name in brand_names:
            brand, _ = Brand.objects.get_or_create(
                slug=slugify(name),
                defaults={'name': name, 'is_featured': True}
            )
            brands[name] = brand
        self.stdout.write('  ✓ Brands created')

        # Create products
        products_data = [
            # Phones
            ('Samsung Galaxy S24 Ultra', brands['Samsung'], categories['Phones'], 1199, 999, 'Flagship smartphone with 200MP camera'),
            ('Samsung Galaxy A55 5G', brands['Samsung'], categories['Phones'], 399, 349, 'Mid-range 5G phone with great camera'),
            ('Apple iPhone 15 Pro Max', brands['Apple'], categories['Phones'], 1199, None, 'Premium Apple flagship'),
            ('Apple iPhone 15', brands['Apple'], categories['Phones'], 799, 749, 'Latest iPhone with A16 Bionic'),
            ('Xiaomi 14 Pro', brands['Xiaomi'], categories['Phones'], 799, 699, 'Leica camera smartphone'),
            ('Xiaomi Redmi Note 13 Pro', brands['Xiaomi'], categories['Phones'], 299, 279, 'Budget 5G phone'),
            ('Tecno Phantom V Fold 5G', brands['Tecno'], categories['Phones'], 699, None, 'Africa\'s first foldable phone'),
            ('Tecno Spark 20 Pro+', brands['Tecno'], categories['Phones'], 179, 159, 'Best budget phone'),
            ('Infinix Zero 30 5G', brands['Infinix'], categories['Phones'], 249, 229, 'Great selfie phone'),
            
            # Laptops
            ('Samsung Galaxy Book4 Pro 360', brands['Samsung'], categories['Laptops'], 1299, 1099, '2-in-1 laptop with AMOLED screen'),
            ('Apple MacBook Air M3', brands['Apple'], categories['Laptops'], 1099, None, 'Powerful and thin laptop'),
            ('HP Pavilion 15', brands['HP'], categories['Laptops'], 549, 449, 'Everyday laptop for work'),
            ('Lenovo IdeaPad Slim 5', brands['Lenovo'], categories['Laptops'], 499, None, 'Slim and fast laptop'),
            
            # Tablets
            ('Samsung Galaxy Tab S9+', brands['Samsung'], categories['Tablets'], 799, 699, 'Large AMOLED tablet'),
            ('Apple iPad Air M2', brands['Apple'], categories['Tablets'], 599, None, 'iPad with M2 chip'),
            
            # Audio
            ('Samsung Galaxy Buds2 Pro', brands['Samsung'], categories['Audio'], 199, 149, 'ANC wireless earbuds'),
            ('JBL Tune 770NC Headphones', brands['JBL'], categories['Audio'], 99, 79, 'Wireless headphones with ANC'),
            ('JBL Charge 5 Speaker', brands['JBL'], categories['Audio'], 139, 119, 'Portable Bluetooth speaker'),
            
            # Accessories
            ('USB-C Fast Charger 65W', brands['Infinix'], categories['Accessories'], 35, 29, '3-port USB-C charger'),
            ('Power Bank 20000mAh', brands['Infinix'], categories['Accessories'], 45, 39, 'Portable power bank'),
        ]

        product_count = 0
        for name, brand, category, price_usd, sale_price_usd, description in products_data:
            if Product.objects.filter(name=name).exists():
                continue
                
            # Convert USD to KES (rate: 1 USD = 129.50 KES)
            kes_rate = Decimal('129.50')
            price_kes = (Decimal(str(price_usd)) * kes_rate).quantize(Decimal('1'))
            sale_price_kes = (Decimal(str(sale_price_usd)) * kes_rate).quantize(Decimal('1')) if sale_price_usd else None

            product = Product.objects.create(
                name=name,
                slug=slugify(name),
                brand=brand,
                category=category,
                description=description,
                short_description=description[:100],
                price_usd=Decimal(str(price_usd)),
                sale_price_usd=Decimal(str(sale_price_usd)) if sale_price_usd else None,
                price_kes=price_kes,
                sale_price_kes=sale_price_kes,
                is_featured=True,
                is_best_seller=True,
                is_new_arrival=True,
                is_prime=True,
            )
            
            # Create a variant
            ProductVariant.objects.create(
                product=product,
                name='Standard',
                price_usd=Decimal(str(price_usd)),
                price_kes=price_kes,
                stock=50,
            )
            
            product_count += 1
            self.stdout.write(f'  + {name}')

        self.stdout.write(self.style.SUCCESS(f'\n✅  Seeding complete! Created {product_count} products'))
