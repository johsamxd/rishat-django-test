from django.db import models
from utils.models import AbstractModel

class Currency(models.TextChoices):
    USD = "usd", "USD"
    EUR = "eur", "EUR"
    RUB = "rub", "RUB"


class Item(AbstractModel):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название"
    )

    description = models.CharField(
        max_length=255,
        verbose_name="Описание"
    )

    price = models.PositiveIntegerField(
        help_text="Цена в центах, как требует Stripe",
        verbose_name="Цена"
    )

    currency = models.CharField(
        max_length=10,
        choices=Currency.choices,
        default=Currency.USD
    )

    def __str__(self):
        return f"{self.name} {self.price} руб. ({self.createdAt})"
    
    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ['-createdAt']