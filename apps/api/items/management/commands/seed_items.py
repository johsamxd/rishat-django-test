from django.core.management.base import BaseCommand
from items.models import Item


class Command(BaseCommand):
    help = "Seeds the database with test Items"

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Seeding Items…"))

        data = [
            {
                "name": "iPhone 15",
                "description": "Флагманский смартфон Apple",
                "price": 129900,  # в центах (1299.00)
                "currency": "usd",
            },
            {
                "name": "MacBook Pro 16",
                "description": "Ноутбук для разработчиков",
                "price": 249900,  # 2499.00
                "currency": "usd",
            },
            {
                "name": "AirPods Pro 2",
                "description": "Наушники с шумоподавлением",
                "price": 24900,  # 249.00
                "currency": "usd",
            },
            {
                "name": "PlayStation 5",
                "description": "Игровая консоль нового поколения",
                "price": 55900,  # 559.00
                "currency": "usd",
            },
            {
                "name": "Electric Kettle",
                "description": "Электрический чайник 1.7L",
                "price": 3900,  # 39.00
                "currency": "eur",
            },
            {
                "name": "Office Chair",
                "description": "Эргономичное кресло",
                "price": 12900,  # 129.00
                "currency": "eur",
            },
            {
                "name": "Пылесос Samsung",
                "description": "Мощный пылесос 2000W",
                "price": 99900,  # 999.00
                "currency": "rub",
            },
            {
                "name": "Электрогриль Tefal",
                "description": "Гриль для приготовления мяса и овощей",
                "price": 49900,  # 499.00
                "currency": "rub",
            },
        ]

        for item_data in data:
            obj, created = Item.objects.get_or_create(
                name=item_data["name"],
                defaults=item_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Created: {obj.name}"))
            else:
                self.stdout.write(self.style.NOTICE(f"• Exists: {obj.name}"))

        self.stdout.write(self.style.SUCCESS("Items seeding complete!"))
