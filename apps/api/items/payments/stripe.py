import stripe

from items.models import Item
from .base import PaymentProvider
from src.settings import STRIPE_SECRET_KEY

class StripePaymentProvider(PaymentProvider):

    def __init__(self):
        stripe.api_key = STRIPE_SECRET_KEY

    def create_checkout_session(self, item: Item) -> str:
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
            success_url="https://example.com/success",
            cancel_url="https://example.com/cancel",
        )
        return session.id
