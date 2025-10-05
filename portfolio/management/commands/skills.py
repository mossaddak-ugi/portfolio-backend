from django.core.management.base import BaseCommand
from portfolio.models import Skills


class Command(BaseCommand):
    help = "Generate 10 sample skills"

    def handle(self, *args, **options):
        skills_data = [
            {
                "name": "Python",
                "percentage": 95,
                "icon": "fab fa-python",
                "category": "Programming",
            },
            {
                "name": "Django",
                "percentage": 90,
                "icon": "fab fa-django",
                "category": "Framework",
            },
            {
                "name": "JavaScript",
                "percentage": 85,
                "icon": "fab fa-js-square",
                "category": "Programming",
            },
            {
                "name": "React",
                "percentage": 80,
                "icon": "fab fa-react",
                "category": "Framework",
            },
            {
                "name": "PostgreSQL",
                "percentage": 75,
                "icon": "fas fa-database",
                "category": "Database",
            },
            {
                "name": "Docker",
                "percentage": 70,
                "icon": "fab fa-docker",
                "category": "DevOps",
            },
            {
                "name": "Git",
                "percentage": 88,
                "icon": "fab fa-git-alt",
                "category": "Tools",
            },
            {
                "name": "HTML/CSS",
                "percentage": 92,
                "icon": "fab fa-html5",
                "category": "Frontend",
            },
            {
                "name": "AWS",
                "percentage": 65,
                "icon": "fab fa-aws",
                "category": "Cloud",
            },
            {
                "name": "REST APIs",
                "percentage": 85,
                "icon": "fas fa-code",
                "category": "Backend",
            },
        ]

        for skill_data in skills_data:
            skill, created = Skills.objects.get_or_create(
                name=skill_data["name"], defaults=skill_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"Successfully created skill: {skill.name}")
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f"Skill already exists: {skill.name}")
                )

        self.stdout.write(self.style.SUCCESS("Successfully generated skills data"))
