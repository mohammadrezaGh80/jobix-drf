from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class Employer(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="employer", verbose_name=_("User"))
    profile = models.ImageField(upload_to="employers/profiles/", blank=True, null=True, verbose_name=_("Profile"))

    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name=_("Created Datetime"))
    modified_datetime = models.DateTimeField(auto_now=True, verbose_name=_("Modified Datetime"))

    def __str__(self):
        return f"{self.user} Employer"

    class Meta:
        verbose_name = _("Employer")
        verbose_name_plural = _("Employers")
