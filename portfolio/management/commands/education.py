from django.core.management.base import BaseCommand
from portfolio.models import Education
from datetime import date


class Command(BaseCommand):
    help = "Generate 2 sample education records"

    def handle(self, *args, **options):
        education_data = [
            {
                "degree": "Bachelor of Science in Computer Science",
                "field_of_study": "Computer Science",
                "institution": "University of California, Berkeley",
                "degree_type": "bachelor",
                "location": "Berkeley, CA",
                "start_date": date(2014, 9, 1),
                "end_date": date(2018, 5, 15),
                "grade": "3.7 GPA",
                "description": """Comprehensive computer science program covering algorithms, data structures, 
                software engineering, and system design. Specialized in web development and database systems.""",
                "activities": """• President of Computer Science Student Association
                • Member of ACM Programming Contest Team
                • Volunteer tutor for introductory programming courses
                • Participated in multiple hackathons winning 2nd place in TechCrunch Disrupt""",
                "is_completed": True,
            },
            {
                "degree": "Master of Science in Software Engineering",
                "field_of_study": "Software Engineering",
                "institution": "Stanford University",
                "degree_type": "master",
                "location": "Stanford, CA",
                "start_date": date(2021, 9, 1),
                "end_date": date(2023, 6, 15),
                "grade": "3.9 GPA",
                "description": """Advanced software engineering program focusing on scalable system design, 
                distributed systems, and modern development methodologies. Thesis on microservices architecture.""",
                "activities": """• Graduate Teaching Assistant for Software Engineering course
                • Research assistant in Distributed Systems Lab
                • Member of Graduate Student Council
                • Organized tech talks and networking events""",
                "is_completed": True,
            },
        ]

        for edu_data in education_data:
            education, created = Education.objects.get_or_create(
                degree=edu_data["degree"],
                institution=edu_data["institution"],
                defaults=edu_data,
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Successfully created education: {education.degree} - {education.institution}"
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"Education already exists: {education.degree} - {education.institution}"
                    )
                )

        self.stdout.write(self.style.SUCCESS("Successfully generated education data"))
