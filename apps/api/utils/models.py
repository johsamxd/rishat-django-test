from django.db import models


class AbstractTimeTrackable(models.Model):
    createdAt = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updatedAt = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        abstract = True
        ordering = ("created_at", "updated_at")


class AbstractModel(AbstractTimeTrackable, models.Model):
    class Meta:
        abstract = True