from django.db import models
from django.utils.translation import gettext_lazy as _


class Province(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name=_("Name"))

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Province")
        verbose_name_plural = _("Provinces")


class City(models.Model):
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    province = models.ForeignKey(Province, on_delete=models.PROTECT, related_name="cities", verbose_name=_("Province"))

    def __str__(self):
        return self.name
    
    class Meta:
        unique_together = [["name", "province"]]
        verbose_name = _("City")
        verbose_name_plural = _("Cities")
