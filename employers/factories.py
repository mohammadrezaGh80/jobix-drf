from factory.django import DjangoModelFactory

from .models import Employer


class EmployerFactory(DjangoModelFactory):
    class Meta:
        model = Employer