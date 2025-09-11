import factory
from faker import Faker
from factory.django import DjangoModelFactory

from datetime import timedelta
import random

from .models import (
    JobSeeker, Language, JobSeekerLanguage, JobSeekerSkill,
    JobSeekerEducationalBackground, JobSeekerExperience
)

fake = Faker()

TECHNICAL_SKILLS = [
    'Python', 'Django', 'JavaScript', 'React', 'Vue.js', 'Node.js', 'Java',
    'C++', 'C#', 'PHP', 'Laravel', 'SQL', 'PostgreSQL', 'MySQL', 'MongoDB',
    'Redis', 'Docker', 'Kubernetes', 'AWS', 'Azure', 'Git', 'Linux',
    'HTML', 'CSS', 'Bootstrap', 'jQuery', 'Angular', 'TypeScript'
]


class JobSeekerFactory(DjangoModelFactory):
    class Meta:
        model = JobSeeker

    address = factory.LazyFunction(lambda: fake.address())
    martial_status = factory.LazyFunction(lambda: fake.random_element(elements=[JobSeeker.JOB_SEEKER_MARTIAL_STATUS_SINGLE, JobSeeker.JOB_SEEKER_MARTIAL_STATUS_MARRIED]))
    gender = factory.LazyFunction(lambda: fake.random_element(elements=[JobSeeker.JOB_SEEKER_GENDER_MALE, JobSeeker.JOB_SEEKER_GENDER_FEMALE]))
    birth_date = factory.LazyFunction(lambda: fake.date_of_birth(minimum_age=18, maximum_age=65))
    bio = factory.LazyFunction(lambda: fake.text(max_nb_chars=500))
    military_service_status = factory.LazyAttribute(lambda obj: fake.random_element(elements=[JobSeeker.JOB_SEEKER_MILITARY_SERVICE_STATUS_COMPLETED, JobSeeker.JOB_SEEKER_MILITARY_SERVICE_STATUS_EXEMPTED, JobSeeker.JOB_SEEKER_MILITARY_SERVICE_STATUS_EDUCATIONAL_EXEMPTION, JobSeeker.JOB_SEEKER_MILITARY_SERVICE_STATUS_ONGOING, JobSeeker.JOB_SEEKER_MILITARY_SERVICE_STATUS_NOT_SERVED_YET]) if obj.gender == JobSeeker.JOB_SEEKER_GENDER_MALE else "")
    is_disabled = factory.LazyFunction(lambda: fake.boolean(chance_of_getting_true=10))


class LanguageFactory(DjangoModelFactory):
    class Meta:
        model = Language

    name = factory.LazyFunction(lambda: fake.unique.language_name())


class JobSeekerLanguageFactory(DjangoModelFactory):
    class Meta:
        model = JobSeekerLanguage

    proficiency_level = factory.LazyFunction(lambda: fake.random_element(elements=[JobSeekerLanguage.JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_BEGINNER, JobSeekerLanguage.JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_INTERMEDIATE, JobSeekerLanguage.JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_ADVANCED, JobSeekerLanguage.JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_NATIVE]))


class JobSeekerSkillFactory(DjangoModelFactory):
    class Meta:
        model = JobSeekerSkill

    skill = factory.LazyFunction(lambda: fake.random_element(elements=TECHNICAL_SKILLS))


class JobSeekerEducationalBackgroundFactory(DjangoModelFactory):
    class Meta:
        model = JobSeekerEducationalBackground

    degree_level = factory.LazyFunction(lambda: fake.random_element(elements=[JobSeekerEducationalBackground.JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_DIPLOMA, JobSeekerEducationalBackground.JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_ASSOCIATE, JobSeekerEducationalBackground.JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_BACHELOR, JobSeekerEducationalBackground.JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_MASTER, JobSeekerEducationalBackground.JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_PHD]))
    major = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    institution = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    start_date = factory.LazyFunction(lambda: fake.date_between(start_date='-20y', end_date='-10y'))
    end_date = factory.LazyAttribute(lambda obj: fake.date_between(start_date=obj.start_date + timedelta(days=4*365), end_date='-1d') if fake.boolean(chance_of_getting_true=75) else None)
    is_studying = factory.LazyAttribute(lambda obj: True if obj.end_date is None else False)
    description = factory.LazyFunction(lambda: fake.text(max_nb_chars=300))


class JobSeekerExperienceFactory(DjangoModelFactory):
    class Meta:
        model = JobSeekerExperience

    company = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    position = factory.LazyFunction(lambda: " ".join(fake.unique.words(nb=random.randint(2, 4))))
    start_date = factory.LazyFunction(lambda: fake.date_between(start_date='-15y', end_date='-1y'))
    end_date = factory.LazyAttribute(lambda obj: fake.date_between(start_date=obj.start_date + timedelta(days=6*30), end_date='-1d') if fake.boolean(chance_of_getting_true=75) else None)
    description = factory.LazyFunction(lambda: fake.text(max_nb_chars=400))
    is_current_job = factory.LazyAttribute(lambda obj: True if obj.end_date is None else False)
