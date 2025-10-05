from rest_framework import serializers
from .models import Skills, About, Experience, Education, Certifications


class SkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skills
        fields = ["id", "name", "percentage", "icon", "category"]


class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = [
            "id",
            "title",
            "description",
            "resume",
            "short_bio",
            "profile_image",
            "resume_file",
            "phone",
            "email",
            "location",
            "linkedin",
            "twitter",
            "github",
            "website",
            "years_of_experience",
            "is_active",
            "updated_at",
        ]


class ExperienceSerializer(serializers.ModelSerializer):
    duration = serializers.ReadOnlyField()

    class Meta:
        model = Experience
        fields = [
            "id",
            "job_title",
            "company_name",
            "employment_type",
            "location",
            "start_date",
            "end_date",
            "is_current",
            "description",
            "key_achievements",
            "technologies_used",
            "company_logo",
            "created_at",
            "updated_at",
            "duration",
        ]


class EducationSerializer(serializers.ModelSerializer):
    duration = serializers.ReadOnlyField()

    class Meta:
        model = Education
        fields = [
            "id",
            "degree",
            "field_of_study",
            "institution",
            "degree_type",
            "location",
            "start_date",
            "end_date",
            "grade",
            "description",
            "activities",
            "institution_logo",
            "is_completed",
            "created_at",
            "updated_at",
            "duration",
        ]


class CertificationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certifications
        fields = [
            "id",
            "name",
            "issuing_organization",
            "issue_date",
            "expiry_date",
            "credential_id",
            "credential_url",
            "description",
            "skills_gained",
            "certificate_image",
            "organization_logo",
            "is_active",
            "does_not_expire",
            "created_at",
            "updated_at",
        ]
