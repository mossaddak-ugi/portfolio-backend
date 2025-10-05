from django.db import models


class Skills(models.Model):

    name = models.CharField(max_length=100)
    percentage = models.PositiveIntegerField(
        help_text="Skill level in percentage (0-100)"
    )
    icon = models.CharField(
        max_length=100, null=True, blank=True, help_text="CSS class or icon name"
    )
    category = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        help_text="e.g., Programming, Design, Tools",
    )

    class Meta:
        verbose_name_plural = "Skills"
        ordering = ["-percentage", "name"]

    def __str__(self):
        return f"{self.name}"


class About(models.Model):
    title = models.CharField(max_length=200, default="About Me")
    description = models.TextField()
    resume = models.FileField(upload_to="resume/", null=True, blank=True)
    short_bio = models.TextField(max_length=500, help_text="Brief introduction")
    profile_image = models.ImageField(upload_to="profile/", null=True, blank=True)
    resume_file = models.FileField(upload_to="resume/", null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    linkedin = models.URLField(null=True, blank=True)
    twitter = models.URLField(null=True, blank=True)
    github = models.URLField(null=True, blank=True)
    website = models.URLField(null=True, blank=True)
    years_of_experience = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "About"

    def __str__(self):
        return self.title


class Experience(models.Model):
    EMPLOYMENT_TYPE_CHOICES = [
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
        ("contract", "Contract"),
        ("internship", "Internship"),
        ("freelance", "Freelance"),
    ]

    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    employment_type = models.CharField(max_length=10, choices=EMPLOYMENT_TYPE_CHOICES)
    location = models.CharField(max_length=100, null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(
        null=True, blank=True, help_text="Leave blank if currently working"
    )
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    key_achievements = models.TextField(null=True, blank=True)
    technologies_used = models.TextField(
        null=True, blank=True, help_text="Comma-separated list of technologies"
    )
    company_logo = models.ImageField(upload_to="company_logos/", null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"

    @property
    def duration(self):
        end = self.end_date if self.end_date else models.DateField.today()
        return f"{self.start_date.strftime('%b %Y')} - {'Present' if self.is_current else end.strftime('%b %Y')}"


class Education(models.Model):
    DEGREE_TYPE_CHOICES = [
        ("high_school", "High School"),
        ("diploma", "Diploma"),
        ("bachelor", "Bachelor's Degree"),
        ("master", "Master's Degree"),
        ("phd", "PhD"),
        ("certificate", "Certificate"),
        ("other", "Other"),
    ]

    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    degree_type = models.CharField(max_length=11, choices=DEGREE_TYPE_CHOICES)
    location = models.CharField(max_length=100, null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    grade = models.CharField(
        max_length=50, null=True, blank=True, help_text="GPA, Grade, or Score"
    )
    description = models.TextField(null=True, blank=True)
    activities = models.TextField(
        null=True, blank=True, help_text="Extracurricular activities"
    )
    institution_logo = models.ImageField(
        upload_to="institution_logos/", null=True, blank=True
    )
    is_completed = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-end_date", "-start_date"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} - {self.institution}"

    @property
    def duration(self):
        end = self.end_date if self.end_date else "Present"
        return f"{self.start_date.strftime('%Y')} - {end.strftime('%Y') if hasattr(end, 'strftime') else end}"


class Certifications(models.Model):
    name = models.CharField(max_length=200)
    issuing_organization = models.CharField(max_length=200)
    issue_date = models.DateField()
    expiry_date = models.DateField(null=True, blank=True)
    credential_id = models.CharField(max_length=100, null=True, blank=True)
    credential_url = models.URLField(
        null=True, blank=True, help_text="Link to verify certification"
    )
    description = models.TextField(null=True, blank=True)
    skills_gained = models.TextField(
        null=True, blank=True, help_text="Skills or knowledge gained"
    )
    certificate_image = models.ImageField(
        upload_to="certificates/", null=True, blank=True
    )
    organization_logo = models.ImageField(
        upload_to="organization_logos/", null=True, blank=True
    )
    is_active = models.BooleanField(default=True)
    does_not_expire = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-issue_date"]
        verbose_name_plural = "Certifications"

    def __str__(self):
        return f"{self.name} - {self.issuing_organization}"
