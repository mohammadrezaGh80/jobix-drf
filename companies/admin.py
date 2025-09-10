from django.contrib import admin

from . import models


@admin.register(models.Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", )
    ordering = ("name", )
    list_per_page = 10


@admin.register(models.Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "founded_date", "size", "city", "created_datetime", "modified_datetime")
    ordering = ("-created_datetime", )
    list_per_page = 10


@admin.register(models.CompanyEmployer)
class CompanyEmployerAdmin(admin.ModelAdmin):
    list_display = ("id", "company", "employer", "role", )
    ordering = ("-id", )
    list_per_page = 10


@admin.register(models.JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", )
    ordering = ("-id", )
    list_per_page = 10


@admin.register(models.JobBenefit)
class JobBenefitAdmin(admin.ModelAdmin):
    list_display = ("id", "name", )
    ordering = ("-id", )
    list_per_page = 10


@admin.register(models.JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = ("id", "company", "employer", "title", "category", "status", "employment_type", "published_datetime", "salary", "minimum_work_experience", "created_datetime", "modified_datetime")
    ordering = ("-created_datetime", )
    list_per_page = 10
