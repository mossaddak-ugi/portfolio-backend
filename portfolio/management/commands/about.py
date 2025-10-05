from django.core.management.base import BaseCommand
from portfolio.models import About


class Command(BaseCommand):
    help = "Generate 1 sample about record"

    def handle(self, *args, **options):
        about_data = {
            "title": "About Me",
            "description": """I am a passionate full-stack developer with over 5 years of experience in building 
            scalable web applications. I specialize in Python, Django, and modern JavaScript frameworks. 
            I love solving complex problems and creating efficient, user-friendly solutions that make a difference.""",
            "short_bio": """Full-stack developer passionate about creating innovative web solutions with 
            clean code and exceptional user experiences.""",
            "phone": "+1-555-0123",
            "email": "john.developer@example.com",
            "location": "San Francisco, CA",
            "linkedin": "https://linkedin.com/in/johndeveloper",
            "twitter": "https://twitter.com/johndeveloper",
            "github": "https://github.com/johndeveloper",
            "website": "https://johndeveloper.com",
            "years_of_experience": 5,
            "is_active": True,
        }

        about, created = About.objects.get_or_create(
            title=about_data["title"], defaults=about_data
        )

        if created:
            self.stdout.write(
                self.style.SUCCESS(f"Successfully created about record: {about.title}")
            )
        else:
            self.stdout.write(
                self.style.WARNING(f"About record already exists: {about.title}")
            )

        self.stdout.write(self.style.SUCCESS("Successfully generated about data"))
