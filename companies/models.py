from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.postgres.fields import IntegerRangeField

from .validators import salary_validator, size_validator

class Industry(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name=_("Name"))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("Industry")
        verbose_name_plural = _("Industries")


class Company(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name=_("Name"))
    slug = models.SlugField(max_length=255, unique=True, verbose_name=_("Slug"))
    industries = models.ManyToManyField(Industry, related_name="companies", verbose_name=_("Industries"))
    logo = models.ImageField(upload_to="companies/logos/", verbose_name=_("Logo"))
    founded_date = models.DateField(verbose_name=_("Founded Date"))
    website = models.URLField(blank=True, verbose_name=_("Website"))
    size = IntegerRangeField(validators=[size_validator], verbose_name=_("Size"))
    city = models.ForeignKey("locations.City", on_delete=models.PROTECT, related_name="companies", verbose_name=_("City"))
    address = models.TextField(verbose_name=_("Address"))
    description = models.TextField(blank=True, verbose_name=_("Description"))

    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name=_("Created Datetime"))
    modified_datetime = models.DateTimeField(auto_now=True, verbose_name=_("Modified Datetime"))

    def __str__(self):
        return f"{self.name} Company"

    class Meta:
        verbose_name = _("Company")
        verbose_name_plural = _("Companies")


class CompanyEmployer(models.Model):
    COMPANY_EMPLOYER_ROLE_OWNER = "o"
    COMPANY_EMPLOYER_ROLE_RECRUITER = "r"
    COMPANY_EMPLOYER_ROLE_VIEWER = "v"
    COMPANY_EMPLOYER_ROLE = [
        (COMPANY_EMPLOYER_ROLE_OWNER, _("Owner")),
        (COMPANY_EMPLOYER_ROLE_RECRUITER, _("Recruiter")),
        (COMPANY_EMPLOYER_ROLE_VIEWER, _("Viewer")),
    ]

    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name="employers", verbose_name=_("Company"))
    employer = models.ForeignKey("employers.Employer", on_delete=models.PROTECT, related_name="companies", verbose_name=_("Employer"))
    role = models.CharField(max_length=1, choices=COMPANY_EMPLOYER_ROLE, default=COMPANY_EMPLOYER_ROLE_RECRUITER, verbose_name=_("Role"))

    def __str__(self):
        return f"{self.employer} at {self.company} as {self.role}"

    class Meta:
        unique_together = [["company", "employer"]]
        verbose_name = _("Company Employer")
        verbose_name_plural = _("Company Employers")


class JobCategory(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name=_("Name"))
    slug = models.SlugField(max_length=255, unique=True, verbose_name=_("Slug"))

    def __str__(self): 
        return self.name

    class Meta:
        verbose_name = _("Job Category")
        verbose_name_plural = _("Job Categories")


class JobBenefit(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name=_("Name"))
    
    def __str__(self): 
        return self.name
    
    class Meta:
        verbose_name = _("Job Benefit")
        verbose_name_plural = _("Job Benefits")


class JobPost(models.Model):
    JOB_POST_STATUS_DRAFT = "d"
    JOB_POST_STATUS_PUBLISHED = "p"
    JOB_POST_STATUS_EXPIRED = "e"
    JOB_POST_STATUS = [
        (JOB_POST_STATUS_DRAFT, _("Draft")),
        (JOB_POST_STATUS_PUBLISHED, _("Published")),
        (JOB_POST_STATUS_EXPIRED, _("Expired")),
    ]

    JOB_POST_EMPLOYMENT_TYPE_FULL_TIME = "f"
    JOB_POST_EMPLOYMENT_TYPE_PART_TIME = "p"
    JOB_POST_EMPLOYMENT_TYPE_CONTRACT = "c"
    JOB_POST_EMPLOYMENT_TYPE_FREELANCE = "l"
    JOB_POST_EMPLOYMENT_TYPE_INTERN = "i"
    JOB_POST_EMPLOYMENT_TYPE = [
        (JOB_POST_EMPLOYMENT_TYPE_FULL_TIME, _("Full Time")),
        (JOB_POST_EMPLOYMENT_TYPE_PART_TIME, _("Part Time")),
        (JOB_POST_EMPLOYMENT_TYPE_CONTRACT, _("Contract")),
        (JOB_POST_EMPLOYMENT_TYPE_FREELANCE, _("Freelance")),
        (JOB_POST_EMPLOYMENT_TYPE_INTERN, _("Intern")),
    ]

    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name="job_posts", verbose_name=_("Company"))
    employer = models.ForeignKey("employers.Employer", on_delete=models.PROTECT, related_name="job_posts", verbose_name=_("Employer"))
    title = models.CharField(max_length=255, verbose_name=_("Title"))
    slug = models.SlugField(max_length=255, unique=True, verbose_name=_("Slug"))
    category = models.ForeignKey(JobCategory, on_delete=models.PROTECT, related_name="job_posts", verbose_name=_("Category"))
    status = models.CharField(max_length=1, choices=JOB_POST_STATUS, default=JOB_POST_STATUS_DRAFT, verbose_name=_("Status"))
    employment_type = models.CharField(max_length=1, choices=JOB_POST_EMPLOYMENT_TYPE, verbose_name=_("Employment Type"))
    benefits = models.ManyToManyField(JobBenefit, blank=True, related_name="job_posts", verbose_name=_("Benefits"))
    description = models.TextField(verbose_name=_("Description"))
    published_datetime = models.DateTimeField(null=True, blank=True, verbose_name=_("Published Datetime"))
    salary = IntegerRangeField(blank=True, null=True, validators=[salary_validator], verbose_name=_("Salary"))
    minimum_work_experience = models.PositiveSmallIntegerField(blank=True, default=0, verbose_name=_("Minimum Work Experience"))

    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name=_("Created Datetime"))
    modified_datetime = models.DateTimeField(auto_now=True, verbose_name=_("Modified Datetime"))
    
    def __str__(self):
        return f"{self.title} at {self.company} as {self.employment_type}"
    
    class Meta:
        verbose_name = _("Job Post")
        verbose_name_plural = _("Job Posts")
