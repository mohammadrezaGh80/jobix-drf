from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker

import random

from core.factories import CustomUserFactory
from employers.factories import EmployerFactory
from companies.factories import (
    IndustryFactory, CompanyFactory, CompanyEmployerFactory,
    JobCategoryFactory, JobBenefitFactory, JobPostFactory
)
from jobseekers.factories import (
    JobSeekerFactory, LanguageFactory, JobSeekerLanguageFactory,
    JobSeekerSkillFactory, JobSeekerEducationalBackgroundFactory,
    JobSeekerExperienceFactory
)
from core.models import CustomUser
from locations.models import City
from companies.models import Company, JobPost, CompanyEmployer, Industry, JobCategory, JobBenefit
from jobseekers.models import JobSeeker, JobSeekerLanguage, JobSeekerSkill, JobSeekerEducationalBackground, JobSeekerExperience, Language, JobApplication
from jobseekers.factories import TECHNICAL_SKILLS
from employers.models import Employer

NUM_JOB_SEEKERS = 15
NUM_EMPLOYERS = 10
NUM_USERS = NUM_EMPLOYERS + NUM_JOB_SEEKERS
NUM_INDUSTRIES = 15
NUM_COMPANIES = 15
NUM_COMPANY_EMPLOYERS = 15
NUM_JOB_CATEGORIES = 15
NUM_JOB_BENEFITS = 10
NUM_JOB_POSTS = 25
NUM_LANGUAGES = 10
NUM_JOB_SEEKER_LANGUAGES = 40
NUM_JOB_SEEKER_SKILLS = 60
NUM_EDUCATIONAL_BACKGROUNDS = 30
NUM_EXPERIENCES = 20

MODELS = [
    JobApplication,
    JobSeekerExperience,
    JobSeekerEducationalBackground,
    JobSeekerSkill,
    JobSeekerLanguage,
    Language,
    JobSeeker,
    JobPost,
    JobBenefit,
    JobCategory,
    CompanyEmployer,
    Company,
    Industry,
    Employer,
    CustomUser
]


class Command(BaseCommand):
    help = 'Generate fake data for testing'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fake = Faker()
        self.cities = []
        self.users = []
        self.employers = []
        self.industries = []
        self.companies = []
        self.company_employers = []
        self.job_categories = []
        self.job_benefits = []
        self.job_posts = []
        self.job_seekers = []
        self.languages = []
        self.job_seeker_languages = []
        self.job_seeker_skills = []
        self.educational_backgrounds = []
        self.experiences = []
        self.job_applications = []

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to delete existing data...'))
        self.delete_existing_data()
        self.stdout.write(self.style.SUCCESS('Data deleted successfully!\n'))

        self.stdout.write(self.style.SUCCESS('Starting to generate fake data...\n'))
        
        self.load_cities()
        
        self.generate_users()
        self.generate_employers()
        self.generate_industries()
        self.generate_companies()
        self.generate_job_categories()
        self.generate_job_benefits()
        self.generate_job_posts()
        self.generate_job_seekers()
        self.generate_languages()
        self.generate_job_seeker_languages()
        self.generate_job_seeker_skills()
        self.generate_educational_backgrounds()
        self.generate_experiences()
        
        self.stdout.write(self.style.SUCCESS('Fake data generation completed successfully!'))
    
    def delete_existing_data(self):
        for model in MODELS:
            model.objects.all().delete()

    def load_cities(self):
        self.stdout.write('Loading cities from database...')
        self.cities = list(City.objects.all())
        self.stdout.write(f'Loaded {len(self.cities)} cities.', ending='\n\n')

    def get_random_city(self):
        if not self.cities:
            return None
        return random.choice(self.cities)

    def generate_users(self):
        self.stdout.write('Generating users...')
        self.users = CustomUserFactory.create_batch(NUM_USERS)
        self.stdout.write(f'Created {len(self.users)} users.', ending='\n\n')

    def generate_employers(self):
        self.stdout.write('Generating employers...')
        users = self.users[:NUM_EMPLOYERS]

        for user in users:
            employer = EmployerFactory.build(
                user=user
            )
            self.employers.append(employer)
        Employer.objects.bulk_create(self.employers)
        self.stdout.write(f'Created {len(self.employers)} employers.', ending='\n\n')

    def generate_industries(self):
        self.stdout.write('Generating industries...')
        self.industries = IndustryFactory.create_batch(NUM_INDUSTRIES)
        self.stdout.write(f'Created {len(self.industries)} industries.', ending='\n\n')

    def generate_companies(self):
        self.stdout.write('Generating companies...')

        for _ in range(NUM_COMPANIES):
            company = CompanyFactory.build(
                city=self.get_random_city()
            )
            self.companies.append(company)
        Company.objects.bulk_create(self.companies)
        
        for company in self.companies:
            industries = self.fake.random_sample(elements=self.industries, length=self.fake.random_int(min=1, max=3))
            company.industries.set(industries)

            used_combinations = set()
            for _ in range(self.fake.random_int(min=1, max=3)):
                while True:
                    employer = self.fake.random_element(elements=self.employers)
                    combination = (company.id, employer.id)
                    
                    if combination not in used_combinations:
                        used_combinations.add(combination)
                        company_employer = CompanyEmployerFactory.build(
                            company=company,
                            employer=employer
                        )
                        self.company_employers.append(company_employer)
                        break
                    
        CompanyEmployer.objects.bulk_create(self.company_employers)
        
        self.stdout.write(f'Created {len(self.companies)} companies.', ending='\n\n')

    def generate_job_categories(self):
        self.stdout.write('Generating job categories...')
        self.job_categories = JobCategoryFactory.create_batch(NUM_JOB_CATEGORIES)
        self.stdout.write(f'Created {len(self.job_categories)} job categories.', ending='\n\n')

    def generate_job_benefits(self):
        self.stdout.write('Generating job benefits...')
        self.job_benefits = JobBenefitFactory.create_batch(NUM_JOB_BENEFITS)
        self.stdout.write(f'Created {len(self.job_benefits)} job benefits.', ending='\n\n')

    def generate_job_posts(self):
        self.stdout.write('Generating job posts...')
        
        for _ in range(NUM_JOB_POSTS):
            job_post = JobPostFactory.build(
                company=self.fake.random_element(elements=self.companies),
                category=self.fake.random_element(elements=self.job_categories)
            )
            job_post.employer = self.fake.random_element(elements=list(job_post.company.employers.all())).employer
            self.job_posts.append(job_post)
        
        JobPost.objects.bulk_create(self.job_posts)
        
        for job_post in self.job_posts:
            benefits = self.fake.random_sample(elements=self.job_benefits, length=self.fake.random_int(min=0, max=5))
            job_post.benefits.set(benefits)
        
        self.stdout.write(f'Created {len(self.job_posts)} job posts.', ending='\n\n')

    def generate_job_seekers(self):
        self.stdout.write('Generating job seekers...')
        users = self.users[NUM_EMPLOYERS:NUM_EMPLOYERS + NUM_JOB_SEEKERS]
        
        for user in users:
            job_seeker = JobSeekerFactory.build(
                user=user,
                city=self.get_random_city()
            )
            self.job_seekers.append(job_seeker)
        
        JobSeeker.objects.bulk_create(self.job_seekers)
        self.stdout.write(f'Created {len(self.job_seekers)} job seekers.', ending='\n\n')

    def generate_languages(self):
        self.stdout.write('Generating languages...')
        self.languages = LanguageFactory.create_batch(NUM_LANGUAGES)
        self.stdout.write(f'Created {len(self.languages)} languages.', ending='\n\n')

    def generate_job_seeker_languages(self):
        self.stdout.write('Generating job seeker languages...')
        used_combinations = set()
        
        for _ in range(NUM_JOB_SEEKER_LANGUAGES):
            while True:
                job_seeker = self.fake.random_element(elements=self.job_seekers)
                language = self.fake.random_element(elements=self.languages)
                combination = (job_seeker.id, language.id)
                
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    job_seeker_language = JobSeekerLanguageFactory.build(
                        job_seeker=job_seeker,
                        language=language
                    )
                    self.job_seeker_languages.append(job_seeker_language)
                    break
        
        JobSeekerLanguage.objects.bulk_create(self.job_seeker_languages)
        self.stdout.write(f'Created {len(self.job_seeker_languages)} job seeker languages.', ending='\n\n')

    def generate_job_seeker_skills(self):
        self.stdout.write('Generating job seeker skills...')
        used_combinations = set()
                
        for _ in range(NUM_JOB_SEEKER_SKILLS):
            while True:
                job_seeker = self.fake.random_element(elements=self.job_seekers)
                skill = self.fake.random_element(elements=TECHNICAL_SKILLS)
                combination = (job_seeker.id, skill)
                
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    job_seeker_skill = JobSeekerSkillFactory.build(
                        job_seeker=job_seeker,
                        skill=skill
                    )
                    self.job_seeker_skills.append(job_seeker_skill)
                    break
        
        JobSeekerSkill.objects.bulk_create(self.job_seeker_skills)
        self.stdout.write(f'Created {len(self.job_seeker_skills)} job seeker skills.', ending='\n\n')

    def generate_educational_backgrounds(self):
        self.stdout.write('Generating educational backgrounds...')
        
        for _ in range(NUM_EDUCATIONAL_BACKGROUNDS):
            educational_background = JobSeekerEducationalBackgroundFactory.build(
                job_seeker=self.fake.random_element(elements=self.job_seekers)
            )
            self.educational_backgrounds.append(educational_background)
        
        JobSeekerEducationalBackground.objects.bulk_create(self.educational_backgrounds)
        self.stdout.write(f'Created {len(self.educational_backgrounds)} educational backgrounds.', ending='\n\n')

    def generate_experiences(self):
        self.stdout.write('Generating job seeker experiences...')
        
        for _ in range(NUM_EXPERIENCES):
            experience = JobSeekerExperienceFactory.build(
                job_seeker=self.fake.random_element(elements=self.job_seekers)
            )
            self.experiences.append(experience)
        
        JobSeekerExperience.objects.bulk_create(self.experiences)
        self.stdout.write(f'Created {len(self.experiences)} job seeker experiences.', ending='\n\n')
