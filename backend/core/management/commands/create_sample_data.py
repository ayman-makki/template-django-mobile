"""Master management command to create all sample data."""

from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """Create all sample data by calling individual app commands in order."""

    help = "Create all sample data for testing (users and profiles)"

    def add_arguments(self, parser):
        """Add command arguments."""
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear existing data before creating new sample data",
        )
        parser.add_argument(
            "--count",
            type=int,
            default=15,
            help="Number of users to create (default: 15)",
        )

    def handle(self, *args, **options):
        """Execute the command."""
        clear = options["clear"]
        count = options["count"]

        self.stdout.write(self.style.HTTP_INFO("=" * 60))
        self.stdout.write(self.style.HTTP_INFO("Sample Data Generator"))
        self.stdout.write(self.style.HTTP_INFO("=" * 60))
        self.stdout.write("")

        if clear:
            self.stdout.write(
                self.style.WARNING("⚠️  Clear mode enabled - existing data will be deleted")
            )
            self.stdout.write("")

        # Step 1: Create users and profiles
        self.stdout.write(self.style.HTTP_INFO("📋 Creating users and profiles..."))
        self.stdout.write("-" * 40)
        call_command(
            "create_sample_users",
            count=count,
            clear=clear,
            stdout=self.stdout,
            stderr=self.stderr,
        )
        self.stdout.write("")

        # Final summary
        self.stdout.write(self.style.HTTP_INFO("=" * 60))
        self.stdout.write(self.style.SUCCESS("✅ All sample data created successfully!"))
        self.stdout.write(self.style.HTTP_INFO("=" * 60))
        self.stdout.write("")
        self.stdout.write("You can now:")
        self.stdout.write("  • Access the admin at /admin/ with admin@example.com")
        self.stdout.write("  • Login as a user with any user email (password: testpass123)")
        self.stdout.write("  • Explore the API endpoints")
        self.stdout.write("")
