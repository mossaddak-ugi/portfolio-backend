from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_date
from portfolio.models import Certifications


class Command(BaseCommand):
    help = 'Manage certifications: create, update, list, or delete certifications'

    def add_arguments(self, parser):
        parser.add_argument(
            'action',
            type=str,
            choices=['create', 'list', 'update', 'delete'],
            help='Action to perform: create, list, update, or delete'
        )
        parser.add_argument(
            '--id',
            type=int,
            help='Certification ID (required for update and delete)'
        )
        parser.add_argument(
            '--name',
            type=str,
            help='Certification name'
        )
        parser.add_argument(
            '--organization',
            type=str,
            help='Issuing organization'
        )
        parser.add_argument(
            '--issue-date',
            type=str,
            help='Issue date (YYYY-MM-DD format)'
        )
        parser.add_argument(
            '--expiry-date',
            type=str,
            help='Expiry date (YYYY-MM-DD format)'
        )
        parser.add_argument(
            '--credential-id',
            type=str,
            help='Credential ID'
        )
        parser.add_argument(
            '--credential-url',
            type=str,
            help='URL to verify certification'
        )
        parser.add_argument(
            '--description',
            type=str,
            help='Certification description'
        )
        parser.add_argument(
            '--skills-gained',
            type=str,
            help='Skills or knowledge gained'
        )
        parser.add_argument(
            '--active',
            action='store_true',
            help='Set certification as active'
        )
        parser.add_argument(
            '--inactive',
            action='store_true',
            help='Set certification as inactive'
        )
        parser.add_argument(
            '--does-not-expire',
            action='store_true',
            help='Set certification as non-expiring'
        )

    def handle(self, *args, **options):
        action = options['action']

        if action == 'list':
            self.list_certifications()
        elif action == 'create':
            self.create_certification(options)
        elif action == 'update':
            self.update_certification(options)
        elif action == 'delete':
            self.delete_certification(options)

    def list_certifications(self):
        """List all certifications"""
        certifications = Certifications.objects.all()

        if not certifications.exists():
            self.stdout.write(
                self.style.WARNING('No certifications found.')
            )
            return

        self.stdout.write(
            self.style.SUCCESS(f'Found {certifications.count()} certifications:')
        )
        self.stdout.write('')

        for cert in certifications:
            status = "Active" if cert.is_active else "Inactive"
            expiry_info = "Does not expire" if cert.does_not_expire else f"Expires: {cert.expiry_date or 'Not set'}"

            self.stdout.write(f"ID: {cert.id}")
            self.stdout.write(f"Name: {cert.name}")
            self.stdout.write(f"Organization: {cert.issuing_organization}")
            self.stdout.write(f"Issue Date: {cert.issue_date}")
            self.stdout.write(f"Expiry: {expiry_info}")
            self.stdout.write(f"Status: {status}")
            if cert.credential_id:
                self.stdout.write(f"Credential ID: {cert.credential_id}")
            if cert.credential_url:
                self.stdout.write(f"Verification URL: {cert.credential_url}")
            self.stdout.write("-" * 50)

    def create_certification(self, options):
        """Create a new certification"""
        name = options.get('name')
        organization = options.get('organization')
        issue_date = options.get('issue_date')

        if not all([name, organization, issue_date]):
            self.stdout.write(
                self.style.ERROR(
                    'Required fields: --name, --organization, --issue-date'
                )
            )
            return

        try:
            parsed_issue_date = parse_date(issue_date)
            if not parsed_issue_date:
                raise ValueError("Invalid date format")
        except ValueError:
            self.stdout.write(
                self.style.ERROR(
                    'Invalid issue date format. Use YYYY-MM-DD'
                )
            )
            return

        cert_data = {
            'name': name,
            'issuing_organization': organization,
            'issue_date': parsed_issue_date,
        }

        # Handle optional fields
        if options.get('expiry_date'):
            try:
                cert_data['expiry_date'] = parse_date(options['expiry_date'])
            except ValueError:
                self.stdout.write(
                    self.style.ERROR(
                        'Invalid expiry date format. Use YYYY-MM-DD'
                    )
                )
                return

        if options.get('credential_id'):
            cert_data['credential_id'] = options['credential_id']

        if options.get('credential_url'):
            cert_data['credential_url'] = options['credential_url']

        if options.get('description'):
            cert_data['description'] = options['description']

        if options.get('skills_gained'):
            cert_data['skills_gained'] = options['skills_gained']

        if options.get('active'):
            cert_data['is_active'] = True
        elif options.get('inactive'):
            cert_data['is_active'] = False

        if options.get('does_not_expire'):
            cert_data['does_not_expire'] = True

        try:
            certification = Certifications.objects.create(**cert_data)
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully created certification: {certification.name} (ID: {certification.id})'
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error creating certification: {str(e)}')
            )

    def update_certification(self, options):
        """Update an existing certification"""
        cert_id = options.get('id')
        if not cert_id:
            self.stdout.write(
                self.style.ERROR('--id is required for update action')
            )
            return

        try:
            certification = Certifications.objects.get(id=cert_id)
        except Certifications.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'Certification with ID {cert_id} not found')
            )
            return

        # Update fields if provided
        updated_fields = []