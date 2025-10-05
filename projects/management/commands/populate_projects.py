from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from projects.models import Project, Category, ProjectImage
import random
from faker import Faker
from PIL import Image
import io


class Command(BaseCommand):
    help = "Generate 20 sample projects with categories and images"

    def __init__(self):
        super().__init__()
        self.fake = Faker()

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear existing projects before generating new ones",
        )

    def handle(self, *args, **options):
        if options["clear"]:
            self.stdout.write("Clearing existing projects...")
            Project.objects.all().delete()
            ProjectCategory.objects.all().delete()

        # Create categories first
        self.stdout.write("Creating project categories...")
        categories = self.create_categories()

        # Generate projects
        self.stdout.write("Generating 20 sample projects...")
        for i in range(1, 21):
            project = self.create_project(i, categories)
            self.create_project_images(project)

            if i % 5 == 0:
                self.stdout.write(f"Generated {i} projects...")

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully generated {Project.objects.count()} projects with "
                f"{ProjectImage.objects.count()} images"
            )
        )

    def create_categories(self):
        """Create project categories"""
        category_data = [
            {
                "title": "Web Development",
                "details": "Full-stack web applications and websites",
            },
            {
                "title": "Mobile Development",
                "details": "iOS and Android mobile applications",
            },
            {
                "title": "Desktop Applications",
                "details": "Cross-platform desktop software solutions",
            },
            {
                "title": "Data Science",
                "details": "Machine learning and data analysis projects",
            },
            {
                "title": "DevOps & Infrastructure",
                "details": "Cloud infrastructure and deployment automation",
            },
        ]

        categories = []
        for data in category_data:
            category, created = Category.objects.get_or_create(
                title=data["title"], defaults={"details": data["details"]}
            )
            categories.append(category)
            if created:
                self.stdout.write(f"Created category: {category.title}")

        return categories

    def create_project(self, index, categories):
        """Create a single project"""
        project_templates = [
            {
                "title_template": "E-commerce Platform",
                "main_points": "Shopping cart, Payment integration, Admin dashboard",
                "details": "Full-featured e-commerce platform with user authentication, product catalog, shopping cart functionality, and payment processing integration.",
                "tech_stack": ["Django", "React", "PostgreSQL", "Stripe API"],
            },
            {
                "title_template": "Task Management App",
                "main_points": "Real-time updates, Team collaboration, Progress tracking",
                "details": "Collaborative task management application with real-time updates, team workspaces, and comprehensive progress tracking features.",
                "tech_stack": ["Vue.js", "Node.js", "MongoDB", "Socket.io"],
            },
            {
                "title_template": "Social Media Dashboard",
                "main_points": "Analytics, Content scheduling, Multi-platform support",
                "details": "Comprehensive social media management dashboard with analytics, content scheduling, and support for multiple platforms.",
                "tech_stack": ["React", "Python", "Redis", "Twitter API"],
            },
            {
                "title_template": "Weather Forecast App",
                "main_points": "Real-time data, Location-based, Interactive maps",
                "details": "Mobile weather application with real-time weather data, location-based forecasts, and interactive weather maps.",
                "tech_stack": ["Flutter", "Firebase", "OpenWeather API", "Google Maps"],
            },
            {
                "title_template": "Blog CMS",
                "main_points": "Content management, SEO optimization, Comment system",
                "details": "Content management system for bloggers with SEO optimization tools, comment moderation, and social media integration.",
                "tech_stack": ["WordPress", "PHP", "MySQL", "Elasticsearch"],
            },
        ]

        template = random.choice(project_templates)

        project_title = f"{template['title_template']} v{index}"

        # Generate GitHub and live URL
        slug = project_title.lower().replace(" ", "-").replace("v", "version-")
        github_url = f"https://github.com/username/{slug}"
        live_url = (
            f"https://{slug.replace('-', '')}.vercel.app"
            if random.choice([True, False])
            else None
        )

        project = Project.objects.create(
            project_title=project_title,
            main_points=template["main_points"],
            project_details=template["details"]
            + f" Built using {', '.join(template['tech_stack'])}. This project demonstrates advanced programming concepts and best practices in software development.",
            url=live_url,
            github=github_url,
            status=random.choice(
                ["show", "show", "show", "hide"]
            ),  # 75% show, 25% hide
            category=random.choice(categories),
        )

        # Create thumbnail
        self.create_thumbnail(project)

        return project

    def create_thumbnail(self, project):
        """Create a placeholder thumbnail for the project"""
        # Create a simple colored thumbnail
        colors = [
            "#FF6B6B",
            "#4ECDC4",
            "#45B7D1",
            "#96CEB4",
            "#FFEAA7",
            "#DDA0DD",
            "#98D8C8",
        ]
        color = random.choice(colors)

        # Create a simple image with PIL
        img = Image.new("RGB", (400, 300), color=color)

        # Save to BytesIO
        img_io = io.BytesIO()
        img.save(img_io, format="JPEG", quality=85)
        img_io.seek(0)

        # Create Django file
        thumbnail_name = f"thumbnail_{project.id}_{self.fake.uuid4()[:8]}.jpg"
        project.thumbnail.save(
            thumbnail_name, ContentFile(img_io.getvalue()), save=True
        )

    def create_project_images(self, project):
        """Create sample images for the project"""
        num_images = random.randint(2, 5)
        colors = [
            "#FF6B6B",
            "#4ECDC4",
            "#45B7D1",
            "#96CEB4",
            "#FFEAA7",
            "#DDA0DD",
            "#98D8C8",
        ]

        for i in range(num_images):
            color = random.choice(colors)

            # Create different sized images
            sizes = [(800, 600), (1200, 800), (600, 400)]
            size = random.choice(sizes)

            img = Image.new("RGB", size, color=color)

            # Save to BytesIO
            img_io = io.BytesIO()
            img.save(img_io, format="JPEG", quality=85)
            img_io.seek(0)

            # Create Django file
            image_name = f"project_{project.id}_image_{i+1}_{self.fake.uuid4()[:8]}.jpg"

            project_image = ProjectImage.objects.create(project=project)
            project_image.image.save(
                image_name, ContentFile(img_io.getvalue()), save=True
            )
