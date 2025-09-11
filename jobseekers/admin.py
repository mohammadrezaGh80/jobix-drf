from django.contrib import admin

from . import models

@admin.register(models.JobSeeker)
class JobSeekerAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "gender", "city", "martial_status", "military_service_status", "is_foreigner", "is_disabled", "created_datetime", "modified_datetime")
    ordering = ("-created_datetime",)
    list_per_page = 10


@admin.register(models.Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    ordering = ("name",)
    list_per_page = 10


@admin.register(models.JobSeekerLanguage)
class JobSeekerLanguageAdmin(admin.ModelAdmin):
    list_display = ("id", "job_seeker", "language", "proficiency_level")
    ordering = ("-id",)
    list_per_page = 10


@admin.register(models.JobSeekerSkill)
class JobSeekerSkillAdmin(admin.ModelAdmin):
    list_display = ("id", "job_seeker", "skill")
    ordering = ("-id",)
    list_per_page = 10


@admin.register(models.JobSeekerEducationalBackground)
class JobSeekerEducationalBackgroundAdmin(admin.ModelAdmin):
    list_display = ("id", "job_seeker", "major", "degree_level", "institution", "start_date", "end_date", "is_studying")
    ordering = ("-id",)
    list_per_page = 10


@admin.register(models.JobSeekerExperience)
class JobSeekerExperienceAdmin(admin.ModelAdmin):
    list_display = ("id", "job_seeker", "position", "company", "start_date", "end_date", "is_current_job")
    ordering = ("-id",)
    list_per_page = 10


@admin.register(models.JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "job_seeker", "job_post", "status", "send_resume_type", "seen_datetime", "created_datetime", "modified_datetime")
    ordering = ("-created_datetime",)
    list_per_page = 10
