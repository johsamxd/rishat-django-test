from .stripe import StripePaymentProvider
from src.settings import PAYMENT_PROVIDER

def get_payment_provider():
    provider_name = PAYMENT_PROVIDER

    if provider_name == "stripe":
        return StripePaymentProvider()

    raise ValueError(f"Unknown payment provider: {provider_name}")
