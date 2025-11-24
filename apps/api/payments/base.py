from abc import ABC, abstractmethod
from items.models import Item

class PaymentProvider(ABC):

    @abstractmethod
    def create_checkout_session(self, item: Item, success_url: str, cancel_url: str) -> str:
        """
        Возвращает session_id для перенаправления на форму оплаты.
        """
        pass
