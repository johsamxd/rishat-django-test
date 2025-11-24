import stripe

from orders.models import Order
from .base import PaymentProvider
from src.settings import STRIPE_KEYS

class StripePaymentProvider(PaymentProvider):

    def create_checkout_session(self, order: Order, success_url: str, cancel_url: str) -> str:
        keys = STRIPE_KEYS[order.currency]
        stripe.api_key = keys["secret"]

        line_items = [
            {
                "price_data": {
                    "currency": order.currency,
                    "product_data": {
                        "name": item.name,
                        "description": item.description,
                    },
                    "unit_amount": item.price,
                },
                "quantity": 1,
            }
            for item in order.items.all()
        ]

        if order.tax:
            for li in line_items:
                li["tax_rates"] = [order.tax.stripe_tax_rate_id]

        session_args = {
            "mode": "payment",
            "payment_method_types": ["card"],
            "line_items": line_items,
            "success_url": success_url,
            "cancel_url": cancel_url,
        }

        if order.discount:
            session_args["discounts"] = [
                {"coupon": order.discount.stripe_coupon_id}
            ]

        session = stripe.checkout.Session.create(**session_args)

        return session.url
