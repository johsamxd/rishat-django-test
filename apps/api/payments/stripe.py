import stripe

from items.models import Item
from .base import PaymentProvider
from src.settings import STRIPE_SECRET_KEY, STRIPE_KEYS

class StripePaymentProvider(PaymentProvider):

    def create_checkout_session(self, item: Item, success_url: str, cancel_url: str) -> str:
        keys = STRIPE_KEYS[item.currency]
        stripe.api_key = keys["secret"]

        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            mode="payment",
            line_items=[
                {
                    "price_data": {
                        "currency": item.currency,
                        "product_data": {
                            "name": item.name,
                            "description": item.description
                        },
                        "unit_amount": item.price,
                    },
                    "quantity": 1,
                },
            ],
            success_url=success_url,
            cancel_url=cancel_url,
        )
        return session.id
