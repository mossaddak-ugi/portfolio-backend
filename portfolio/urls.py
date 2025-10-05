from django.urls import path
from .views import (
    SkillsListAPIView,
    AboutListAPIView,
    ExperienceListAPIView,
    EducationListAPIView,
    CertificationsListAPIView,
)

app_name = "portfolio"

urlpatterns = [
    path("skills/", SkillsListAPIView.as_view(), name="skills-api"),
    path("about/", AboutListAPIView.as_view(), name="about-api"),
    path("experience/", ExperienceListAPIView.as_view(), name="experience-api"),
    path("education/", EducationListAPIView.as_view(), name="education-api"),
    path(
        "certifications/",
        CertificationsListAPIView.as_view(),
        name="certifications-api",
    ),
]
