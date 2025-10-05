from django.core.management.base import BaseCommand
from portfolio.models import Experience
from datetime import date


class Command(BaseCommand):
    help = "Generate 4 sample experience records"

    def handle(self, *args, **options):
        experiences_data = [
            {
                "job_title": "Senior Full Stack Developer",
                "company_name": "Tech Solutions Inc.",
                "employment_type": "full_time",
                "location": "San Francisco, CA",
                "start_date": date(2022, 1, 15),
                "end_date": None,
                "is_current": True,
                "description": """Lead development of scalable web applications using Django and React. 
                Mentor junior developers and collaborate with cross-functional teams to deliver high-quality products.""",
                "key_achievements": """• Led a team of 5 developers in building a microservices architecture
                • Improved application performance by 40% through code optimization
                • Implemented CI/CD pipelines reducing deployment time by 60%""",
                "technologies_used": "Python, Django, React, PostgreSQL, Docker, AWS, Redis",
            },
            {
                "job_title": "Full Stack Developer",
                "company_name": "StartupXYZ",
                "employment_type": "full_time",
                "location": "Remote",
                "start_date": date(2020, 3, 1),
                "end_date": date(2021, 12, 31),
                "is_current": False,
                "description": """Developed and maintained multiple web applications for various clients. 
                Worked in an agile environment with rapid iteration and deployment cycles.""",
                "key_achievements": """• Built 3 major client applications from scratch
                • Reduced bug reports by 50% through comprehensive testing
                • Implemented responsive design improving mobile usage by 75%""",
                "technologies_used": "Python, Flask, JavaScript, MySQL, Bootstrap, Git",
            },
            {
                "job_title": "Backend Developer",
                "company_name": "DataCorp",
                "employment_type": "full_time",
                "location": "New York, NY",
                "start_date": date(2019, 6, 15),
                "end_date": date(2020, 2, 28),
                "is_current": False,
                "description": """Focused on backend API development and database optimization. 
                Worked with large datasets and implemented efficient data processing solutions.""",
                "key_achievements": """• Optimized database queries reducing response time by 65%
                • Built RESTful APIs handling 10M+ requests daily
                • Implemented data caching strategies improving performance""",
                "technologies_used": "Python, Django REST Framework, PostgreSQL, MongoDB, Celery",
            },
            {
                "job_title": "Junior Web Developer",
                "company_name": "WebAgency Pro",
                "employment_type": "full_time",
                "location": "Los Angeles, CA",
                "start_date": date(2018, 9, 1),
                "end_date": date(2019, 5, 31),
                "is_current": False,
                "description": """Started my professional career developing websites for small businesses. 
                Gained experience in frontend and backend technologies while working on diverse projects.""",
                "key_achievements": """• Completed 15+ client projects successfully
                • Learned multiple programming languages and frameworks
                • Collaborated with designers to implement pixel-perfect designs""",
                "technologies_used": "HTML, CSS, JavaScript, PHP, WordPress, MySQL",
            },
        ]

        for exp_data in experiences_data:
            experience, created = Experience.objects.get_or_create(
                job_title=exp_data["job_title"],
                company_name=exp_data["company_name"],
                defaults=exp_data,
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Successfully created experience: {experience.job_title} at {experience.company_name}"
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"Experience already exists: {experience.job_title} at {experience.company_name}"
                    )
                )

        self.stdout.write(self.style.SUCCESS("Successfully generated experience data"))
