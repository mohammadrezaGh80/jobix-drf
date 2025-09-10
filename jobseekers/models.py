from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.core.validators import FileExtensionValidator


class JobSeeker(models.Model):
    JOB_SEEKER_MARTIAL_STATUS_SINGLE = "s"
    JOB_SEEKER_MARTIAL_STATUS_MARRIED = "m"
    JOB_SEEKER_MARTIAL_STATUS_UNKNOWN = "u"
    JOB_SEEKER_MARTIAL_STATUS = [
        (JOB_SEEKER_MARTIAL_STATUS_MARRIED, _("Married")),
        (JOB_SEEKER_MARTIAL_STATUS_SINGLE, _("Single")),
        (JOB_SEEKER_MARTIAL_STATUS_UNKNOWN, _("Unknown")),
    ]
    
    JOB_SEEKER_GENDER_MALE = "m"
    JOB_SEEKER_GENDER_FEMALE = "f"
    JOB_SEEKER_GENDER_UNKNOWN = "u"
    JOB_SEEKER_GENDER = [
        (JOB_SEEKER_GENDER_MALE, _("Male")),
        (JOB_SEEKER_GENDER_FEMALE, _("Female")),
        (JOB_SEEKER_GENDER_UNKNOWN, _("Unknown")),
    ]

    JOB_SEEKER_MILITARY_SERVICE_STATUS_COMPLETED = "c"
    JOB_SEEKER_MILITARY_SERVICE_STATUS_EXEMPTED = "e"
    JOB_SEEKER_MILITARY_SERVICE_STATUS_EDUCATIONAL_EXEMPTION = "ed"
    JOB_SEEKER_MILITARY_SERVICE_STATUS_ONGOING = "o"
    JOB_SEEKER_MILITARY_SERVICE_STATUS_NOT_SERVED_YET = "n"
    JOB_SEEKER_MILITARY_SERVICE_STATUS_UNKNOWN = "u"
    JOB_SEEKER_MILITARY_SERVICE_STATUS = [
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_COMPLETED, _("Completed")),
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_EXEMPTED, _("Exempted")),
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_EDUCATIONAL_EXEMPTION, _("Educational Exemption")),
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_ONGOING, _("Ongoing")),
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_NOT_SERVED_YET, _("Not Served Yet")),
        (JOB_SEEKER_MILITARY_SERVICE_STATUS_UNKNOWN, _("Unknown")),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="job_seeker", verbose_name=_("User"))
    profile = models.ImageField(upload_to="jobseekers/profiles/", blank=True, null=True, verbose_name=_("Profile"))
    city = models.ForeignKey("locations.City", on_delete=models.PROTECT, blank=True, null=True, related_name="job_seekers", verbose_name=_("City"))
    address = models.TextField(blank=True, verbose_name=_("Address"))
    martial_status = models.CharField(max_length=1, choices=JOB_SEEKER_MARTIAL_STATUS, default=JOB_SEEKER_MARTIAL_STATUS_UNKNOWN, verbose_name=_("Martial Status"))
    gender = models.CharField(max_length=1, choices=JOB_SEEKER_GENDER, default=JOB_SEEKER_GENDER_UNKNOWN, verbose_name=_("Gender"))
    birth_date = models.DateField(blank=True, null=True, verbose_name=_("Birth Date"))
    bio = models.TextField(blank=True, verbose_name=_("Bio"))
    military_service_status = models.CharField(max_length=2, choices=JOB_SEEKER_MILITARY_SERVICE_STATUS, default=JOB_SEEKER_MILITARY_SERVICE_STATUS_UNKNOWN, verbose_name=_("Military Service Status"))
    is_foreigner = models.BooleanField(default=False, verbose_name=_("Is Foreigner"))
    is_disabled = models.BooleanField(default=False, verbose_name=_("Is Disabled"))
    resume = models.FileField(upload_to="jobseekers/resumes/", blank=True, null=True, validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx"])], verbose_name=_("Resume"))
    modified_resume_datetime = models.DateTimeField(blank=True, null=True, verbose_name=_("Modified Resume Datetime"))

    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name=_("Created Datetime"))
    modified_datetime = models.DateTimeField(auto_now=True, verbose_name=_("Modified Datetime"))

    def __str__(self):
        return f"{self.user} Job Seeker"

    class Meta:
        verbose_name = _("Job Seeker")
        verbose_name_plural = _("Job Seekers")


class Language(models.Model):
    name = models.CharField(max_length=128, verbose_name=_("Name"))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("Language")
        verbose_name_plural = _("Languages")
    

class JobSeekerLanguage(models.Model):
    JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_BEGINNER = "b"
    JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_INTERMEDIATE = "i"
    JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_ADVANCED = "a"
    JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_NATIVE = "n"
    JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL = [
        (JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_BEGINNER, _("Beginner")),
        (JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_INTERMEDIATE, _("Intermediate")),
        (JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_ADVANCED, _("Advanced")),
        (JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL_NATIVE, _("Native")),
    ]

    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="languages", verbose_name=_("Job Seeker"))
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name="job_seekers", verbose_name=_("Language"))
    proficiency_level = models.CharField(max_length=1, choices=JOB_SEEKER_LANGUAGE_PROFICIENCY_LEVEL, verbose_name=_("Proficiency Level"))

    def __str__(self):
        return f"{self.job_seeker}({self.language}: {self.proficiency_level})"
    
    class Meta:
        unique_together = [["job_seeker", "language"]]
        verbose_name = _("Job Seeker Language")
        verbose_name_plural = _("Job Seeker Languages")


class JobSeekerSkill(models.Model):
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="skills", verbose_name=_("Job Seeker"))
    skill = models.CharField(max_length=255, verbose_name=_("Skill"))

    def __str__(self):
        return f"{self.job_seeker} - {self.skill}"
    
    class Meta:
        unique_together = [["job_seeker", "skill"]]
        verbose_name = _("Job Seeker Skill")
        verbose_name_plural = _("Job Seeker Skills")


class JobSeekerEducationalBackground(models.Model):
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_DIPLOMA = "d"
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_ASSOCIATE = "a"
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_BACHELOR = "b"
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_MASTER = "m"
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_PHD = "p"
    JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL = [
        (JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_DIPLOMA, _("Diploma")),
        (JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_ASSOCIATE, _("Associate")),
        (JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_BACHELOR, _("Bachelor")),
        (JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_MASTER, _("Master")),
        (JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL_PHD, _("PhD"))
    ]

    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="educational_backgrounds", verbose_name=_("Job Seeker"))
    degree_level = models.CharField(max_length=1, choices=JOB_SEEKER_EDUCATIONAL_BACKGROUND_DEGREE_LEVEL, verbose_name=_("Degree Level"))
    major = models.CharField(max_length=255, verbose_name=_("Major"))
    institution = models.CharField(max_length=255, verbose_name=_("Institution"))
    start_date = models.DateField(verbose_name=_("Start Date"))
    end_date = models.DateField(blank=True, null=True, verbose_name=_("End Date"))
    is_studying = models.BooleanField(default=False, verbose_name=_("Is Studying"))
    description = models.TextField(blank=True, verbose_name=_("Description"))

    def __str__(self):
        return f"{self.job_seeker} {'studying' if self.is_studying else 'studied'} {self.major}({self.degree_level}) at {self.institution}"
    
    class Meta:
        verbose_name = _("Job Seeker Educational Background")
        verbose_name_plural = _("Job Seeker Educational Backgrounds")


class JobSeekerExperience(models.Model):
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="experiences", verbose_name=_("Job Seeker"))
    company = models.CharField(max_length=255, verbose_name=_("Company"))
    position = models.CharField(max_length=255, verbose_name=_("Position"))
    start_date = models.DateField(verbose_name=_("Start Date"))
    end_date = models.DateField(blank=True, null=True, verbose_name=_("End Date"))
    description = models.TextField(blank=True, verbose_name=_("Description"))
    is_current_job = models.BooleanField(default=False, verbose_name=_("Is Current Job"))

    def __str__(self):
        return f"{self.job_seeker} {'working' if self.is_current_job else 'worked'} at {self.company} as {self.position}"

    class Meta:
        verbose_name = _("Job Seeker Experience")
        verbose_name_plural = _("Job Seeker Experiences")


class JobApplication(models.Model):
    JOB_APPLICATION_STATUS_SUBMITTED   = "s"
    JOB_APPLICATION_STATUS_UNDER_REVIEW = "u"
    JOB_APPLICATION_STATUS_ACCEPTED = "a"
    JOB_APPLICATION_STATUS_REJECTED = "r"
    JOB_APPLICATION_STATUS_CANCELLED = "c"
    JOB_APPLICATION_STATUS = [
        (JOB_APPLICATION_STATUS_SUBMITTED, _("Submitted")),
        (JOB_APPLICATION_STATUS_UNDER_REVIEW, _("Under Review")),
        (JOB_APPLICATION_STATUS_ACCEPTED, _("Accepted")),
        (JOB_APPLICATION_STATUS_REJECTED, _("Rejected")),
        (JOB_APPLICATION_STATUS_CANCELLED, _("Cancelled")),
    ]

    JOB_APPLICATION_SEND_RESUME_TYPE_JOBIX = "j"
    JOB_APPLICATION_SEND_RESUME_TYPE_ATTACHED = "a"
    JOB_APPLICATION_SEND_RESUME_TYPE = [
        (JOB_APPLICATION_SEND_RESUME_TYPE_JOBIX, _("Jobix")),
        (JOB_APPLICATION_SEND_RESUME_TYPE_ATTACHED, _("Attached")),
    ]

    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="applications", verbose_name=_("Job Seeker"))
    job_post = models.ForeignKey("companies.JobPost", on_delete=models.CASCADE, related_name="applications", verbose_name=_("Job Post"))
    status = models.CharField(max_length=1, choices=JOB_APPLICATION_STATUS, default=JOB_APPLICATION_STATUS_SUBMITTED, verbose_name=_("Status"))
    send_resume_type = models.CharField(max_length=1, choices=JOB_APPLICATION_SEND_RESUME_TYPE, verbose_name=_("Send Resume Type"))
    resume = models.FileField(upload_to="jobseekers/applications/resumes/", blank=True, null=True, validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx"])], verbose_name=_("Resume"))
    reason = models.TextField(blank=True, verbose_name=_("Reason"))
    seen_datetime = models.DateTimeField(blank=True, null=True, verbose_name=_("Seen Datetime"))

    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name=_("Created Datetime"))
    modified_datetime = models.DateTimeField(auto_now=True, verbose_name=_("Modified Datetime"))

    def __str__(self):
        return f"{self.job_seeker} submitted an application for {self.job_post.title}"

    class Meta:
        unique_together = [["job_seeker", "job_post"]]
        verbose_name = _("Job Application")
        verbose_name_plural = _("Job Applications")
