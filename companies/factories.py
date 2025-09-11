import factory
from faker import Faker
from factory.django import DjangoModelFactory
from django.utils.text import slugify
from django.utils import timezone

import random

from .models import Industry, Company, CompanyEmployer, JobCategory, JobBenefit, JobPost

fake = Faker()


class IndustryFactory(DjangoModelFactory):
    class Meta:
        model = Industry

    name = factory.LazyFunction(lambda: fake.unique.word())


class CompanyFactory(DjangoModelFactory):
    class Meta:
        model = Company

    name = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    slug = factory.LazyAttribute(lambda obj: slugify(obj.name))
    founded_date = factory.LazyFunction(lambda: fake.date_between(start_date='-100y', end_date='-1y'))
    website = factory.LazyFunction(lambda: fake.url())
    size = factory.LazyFunction(lambda: create_size_range())
    address = factory.LazyFunction(lambda: fake.address())
    description = factory.LazyFunction(lambda: fake.text(max_nb_chars=500))


class CompanyEmployerFactory(DjangoModelFactory):
    class Meta:
        model = CompanyEmployer

    role = factory.LazyFunction(lambda: fake.random_element(elements=[CompanyEmployer.COMPANY_EMPLOYER_ROLE_OWNER, CompanyEmployer.COMPANY_EMPLOYER_ROLE_RECRUITER]))


class JobCategoryFactory(DjangoModelFactory):
    class Meta:
        model = JobCategory

    name = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    slug = factory.LazyAttribute(lambda obj: slugify(obj.name))


class JobBenefitFactory(DjangoModelFactory):
    class Meta:
        model = JobBenefit

    name = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))


class JobPostFactory(DjangoModelFactory):
    class Meta:
        model = JobPost
    
    title = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    slug = factory.LazyAttribute(lambda obj: slugify(obj.title))
    status = factory.LazyFunction(lambda: fake.random_element(elements=[JobPost.JOB_POST_STATUS_DRAFT, JobPost.JOB_POST_STATUS_PUBLISHED]))
    employment_type = factory.LazyFunction(lambda: fake.random_element(elements=[JobPost.JOB_POST_EMPLOYMENT_TYPE_FULL_TIME, JobPost.JOB_POST_EMPLOYMENT_TYPE_PART_TIME, JobPost.JOB_POST_EMPLOYMENT_TYPE_CONTRACT, JobPost.JOB_POST_EMPLOYMENT_TYPE_FREELANCE, JobPost.JOB_POST_EMPLOYMENT_TYPE_INTERN]))
    description = factory.LazyFunction(lambda: fake.text(max_nb_chars=1000))
    published_datetime = factory.LazyAttribute(lambda obj: fake.date_time_between(start_date='-50d', end_date='-1d', tzinfo=timezone.get_current_timezone()) if obj.status == JobPost.JOB_POST_STATUS_PUBLISHED else None)
    salary = factory.LazyFunction(lambda: create_salary_range() if fake.boolean(chance_of_getting_true=80) else None)
    minimum_work_experience = factory.LazyFunction(lambda: fake.random_int(min=0, max=10))


def create_size_range():
    min_size = fake.random_int(min=1, max=100)
    max_size = fake.random_int(min=min_size, max=min_size + 500)
    return (min_size, max_size)


def create_salary_range():
    min_salary = fake.random_int(min=1000000, max=5000000) 
    max_salary = fake.random_int(min=min_salary, max=min_salary + 10000000)
    return (min_salary, max_salary)
