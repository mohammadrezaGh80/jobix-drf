from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models
from django.utils.translation import gettext_lazy as _

from .validators import PhoneValidator


class CustomUserManager(BaseUserManager):
    def create_user(self, email, first_name, last_name, password=None, **extra_fields):
        if not email:
            raise ValueError(_("Email is required"))
        if not first_name:
            raise ValueError(_("First Name is required"))
        if not last_name:
            raise ValueError(_("Last Name is required"))
        
        email = self.normalize_email(email)
        user = self.model(email=email, first_name=first_name, last_name=last_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, first_name, last_name, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError(_("Superuser must have set is_staff to True."))
        if extra_fields.get("is_superuser") is not True:
            raise ValueError(_("Superuser must have set is_superuser to True."))
        
        return self.create_user(email, first_name, last_name, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    phone_validator = PhoneValidator()

    email = models.EmailField(unique=True, verbose_name=_("Email"))
    phone = models.CharField(max_length=11, blank=True, validators=[phone_validator], verbose_name=_("Phone"))
    first_name = models.CharField(max_length=128, verbose_name=_("First Name"))
    last_name = models.CharField(max_length=128, verbose_name=_("Last Name"))

    is_active = models.BooleanField(default=True, verbose_name=_("Active Status"))
    is_staff = models.BooleanField(default=False, verbose_name=_("Staff Status"))

    objects = CustomUserManager()

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.email

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["phone"], 
                condition=~models.Q(phone=""), 
                violation_error_message=_("Phone number already exists."), 
                name="unique_phone_if_not_empty"
            )
        ]
        verbose_name = _("User")
        verbose_name_plural = _("Users")
