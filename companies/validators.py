from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def size_validator(value):
    if value.lower is not None and value.lower < 1:
        raise ValidationError(_("Minimum size must be greater than or equal to 1."))
        
    if value.upper is not None and value.upper < 1:
        raise ValidationError(_("Maximum size must be greater than or equal to 1."))


def salary_validator(value):
    if value.lower is not None and value.lower < 1_000_000:
        raise ValidationError(_("Minimum salary must be greater than 1,000,000 toman."))

    if value.upper is not None and value.upper < 1_000_000:
        raise ValidationError(_("Maximum salary must be greater than 1,000,000 toman."))
