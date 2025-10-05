from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=100)
    details = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.title


class Project(models.Model):
    STATUS_CHOICES = [
        ("show", "Show"),
        ("hide", "Hide"),
    ]

    project_title = models.CharField(max_length=200)
    main_points = models.TextField()
    project_details = models.TextField(null=True, blank=True)
    thumbnail = models.ImageField(upload_to="project_thumbnails/")
    url = models.URLField(null=True, blank=True)
    github = models.URLField()
    status = models.CharField(max_length=4, choices=STATUS_CHOICES, default="show")
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="projects"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.project_title


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="project_images/", null=True, blank=True)

    def __str__(self):
        return f"Image for {self.project.project_title}"
