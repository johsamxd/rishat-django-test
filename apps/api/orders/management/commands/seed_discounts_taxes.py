from django.core.management.base import BaseCommand
from orders.models import Discount, Tax


class Command(BaseCommand):
    help = "Seeds Discount and Tax (Stripe created automatically via model.save)"

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Creating Discounts and Taxes…"))

        # ---------- DISCOUNTS ----------
        discounts = [
            {"name": "New Year 10%", "percent_off": 10},
            {"name": "Black Friday 30%", "percent_off": 30},
        ]

        for d in discounts:
            obj, created = Discount.objects.get_or_create(
                name=d["name"],
                defaults={"percent_off": d["percent_off"]}
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Discount created: {obj.name}"))
            else:
                self.stdout.write(self.style.NOTICE(f"• Discount exists: {obj.name}"))

        # ---------- TAXES ----------
        taxes = [
            {"name": "VAT 20%", "percentage": 20},
            {"name": "Reduced VAT 10%", "percentage": 10},
        ]

        for t in taxes:
            obj, created = Tax.objects.get_or_create(
                name=t["name"],
                defaults={"percentage": t["percentage"]}
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Tax created: {obj.name}"))
            else:
                self.stdout.write(self.style.NOTICE(f"• Tax exists: {obj.name}"))

        self.stdout.write(self.style.SUCCESS("Seeding complete!"))
