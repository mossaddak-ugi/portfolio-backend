from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from .models import Skills, About, Experience, Education, Certifications
from .serializers import (
    SkillsSerializer,
    AboutSerializer,
    ExperienceSerializer,
    EducationSerializer,
    CertificationsSerializer,
)


class SkillsListAPIView(ListAPIView):
    queryset = Skills.objects.all()
    serializer_class = SkillsSerializer
    permission_classes = [AllowAny]


class AboutListAPIView(ListAPIView):
    queryset = About.objects.all()
    serializer_class = AboutSerializer
    permission_classes = [AllowAny]


class ExperienceListAPIView(ListAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [AllowAny]


class EducationListAPIView(ListAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer
    permission_classes = [AllowAny]


class CertificationsListAPIView(ListAPIView):
    queryset = Certifications.objects.all()
    serializer_class = CertificationsSerializer
    permission_classes = [AllowAny]
