from django.contrib import admin

from . import models


@admin.register(models.Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", )
    ordering = ("-id", )
    list_per_page = 10

@admin.register(models.City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "province")
    ordering = ("-id", )
    list_per_page = 10
