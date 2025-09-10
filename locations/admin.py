from django.contrib import admin

from . import models


@admin.register(models.Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", )
    ordering = ("name", )

@admin.register(models.City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "province")
    ordering = ("name", )
