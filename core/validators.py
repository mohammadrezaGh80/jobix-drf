from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _


class PhoneValidator(RegexValidator):
    regex = r'^09[0-9]{9}$'
    message = _('Phone number must be start with 09 and 11 character length.')
