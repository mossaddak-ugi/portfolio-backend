from rest_framework import serializers
from .models import Project, ProjectImage, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "title", "details"]


class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = ["id", "image"]


class ProjectSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "project_title",
            "main_points",
            "project_details",
            "thumbnail",
            "url",
            "github",
            "status",
            "category",
            "images",
            "created_at",
            "updated_at",
        ]
