from django.db import models
from django.core.exceptions import ValidationError
from utils.models import AbstractModel
from items.models import Item, Currency


class Order(AbstractModel):
    items = models.ManyToManyField(
        Item,
        null=True,
        blank=True,
        related_name="orders",
        verbose_name="Товары"
    )

    currency = models.CharField(
        max_length=10,
        choices=Currency.choices,
        default=Currency.USD
    )

    discount = models.ForeignKey(
        "Discount",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="orders",
        verbose_name="Скидка"
    )

    tax = models.ForeignKey(
        "Tax",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="orders",
        verbose_name="Налог"
    )

    def clean(self):
        currencies = {item.currency for item in self.items.all()}
        if len(currencies) > 1:
            raise ValidationError("Все товары в заказе должны быть в одной валюте")
        self.currency = currencies.pop()

    def calculate_subtotal(self):
        if not self.pk:
            return 0
        return sum(item.price for item in self.items.all())

    def __str__(self):
        return f"Order #{self.id} or 'new'"
    
    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ['-createdAt']
    

class Discount(AbstractModel):
    name = models.CharField(max_length=100)
    stripe_coupon_id = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Скидка"
        verbose_name_plural = "Скидки"
        ordering = ['-createdAt']
    

class Tax(AbstractModel):
    name = models.CharField(max_length=100)
    stripe_tax_rate_id = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Налог"
        verbose_name_plural = "Налоги"
        ordering = ['-createdAt']


