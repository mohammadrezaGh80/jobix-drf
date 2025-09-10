from django.contrib import admin

from . import models


@admin.register(models.Employer)
class EmployerAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "profile", "created_datetime", "modified_datetime")
    ordering = ("-created_datetime", )
