from abc import ABC, abstractmethod
from orders.models import Order

class PaymentProvider(ABC):

    @abstractmethod
    def create_checkout_session(self, order: Order, success_url: str, cancel_url: str) -> str:
        """
        Возвращает session_id для перенаправления на форму оплаты.
        """
        pass
