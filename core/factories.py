import factory
from faker import Faker
from factory.django import DjangoModelFactory

from .models import CustomUser

fake = Faker()


class CustomUserFactory(DjangoModelFactory):
    class Meta:
        model = CustomUser

    email = factory.LazyFunction(lambda: fake.unique.email())
    first_name = factory.LazyFunction(lambda: fake.first_name())
    last_name = factory.LazyFunction(lambda: fake.last_name())
    phone = factory.LazyFunction(lambda: fake.unique.numerify('09#########'))
    password = factory.PostGenerationMethodCall('set_password', fake.password(length=8))

