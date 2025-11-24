import stripe
from django.core.management.base import BaseCommand

from orders.models import Discount, Tax
from src.settings import STRIPE_SECRET_KEY_USD


class Command(BaseCommand):
    help = "Seeds Discount and Tax from Stripe"

    def handle(self, *args, **options):
        stripe.api_key = STRIPE_SECRET_KEY_USD

        self.stdout.write(self.style.WARNING("Creating Stripe Discounts and Taxes…"))

        # ---------- DISCOUNTS ----------
        discounts = [
            {"name": "New Year 10%", "percent_off": 10},
            {"name": "Black Friday 30%", "percent_off": 30},
        ]

        for d in discounts:
            stripe_coupon = stripe.Coupon.create(
                name=d["name"],
                percent_off=d["percent_off"],
                duration="once",
            )

            obj, created = Discount.objects.get_or_create(
                name=d["name"],
                defaults={
                    "stripe_coupon_id": stripe_coupon["id"]
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Discount created: {obj.name}"))
            else:
                self.stdout.write(self.style.NOTICE(f"• Discount exists: {obj.name}"))


        # ---------- TAXES ----------
        taxes = [
            {"name": "VAT 20%", "percentage": 0.20},
            {"name": "Reduced VAT 10%", "percentage": 0.10},
        ]

        for t in taxes:
            stripe_tax = stripe.TaxRate.create(
                display_name=t["name"],
                percentage=t["percentage"] * 100,
                inclusive=False,
                active=True,
            )

            obj, created = Tax.objects.get_or_create(
                name=t["name"],
                defaults={"stripe_tax_rate_id": stripe_tax["id"]}
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Tax created: {obj.name}"))
            else:
                self.stdout.write(self.style.NOTICE(f"• Tax exists: {obj.name}"))

        self.stdout.write(self.style.SUCCESS("Seeding complete!"))
