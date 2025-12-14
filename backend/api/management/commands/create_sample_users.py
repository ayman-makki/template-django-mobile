"""Management command to create sample users and profiles."""

import random

from django.core.management.base import BaseCommand

from api.models import Profile, User


class Command(BaseCommand):
    """Create sample users with profiles for testing."""

    help = "Create sample users and profiles for testing"

    # Sample first names
    FIRST_NAMES = [
        "John", "Jane", "Michael", "Sarah", "David",
        "Emily", "James", "Emma", "Robert", "Olivia",
        "William", "Sophia", "Daniel", "Isabella", "Matthew",
    ]
    
    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Brown", "Jones",
        "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
        "Anderson", "Taylor", "Thomas", "Moore", "Jackson",
    ]

    CITIES = [
        ("New York", "10001", "USA"),
        ("Los Angeles", "90001", "USA"),
        ("Chicago", "60601", "USA"),
        ("Houston", "77001", "USA"),
        ("Phoenix", "85001", "USA"),
        ("London", "SW1A 1AA", "UK"),
        ("Paris", "75001", "France"),
        ("Berlin", "10115", "Germany"),
        ("Tokyo", "100-0001", "Japan"),
        ("Sydney", "2000", "Australia"),
    ]

    BIOS = [
        "Software developer passionate about mobile apps.",
        "Designer with a love for clean interfaces.",
        "Entrepreneur building the next big thing.",
        "Student learning new technologies every day.",
        "Freelancer working on exciting projects.",
        "Tech enthusiast and open source contributor.",
        "Product manager focused on user experience.",
        "Data scientist exploring machine learning.",
        "",  # Some users without bio
        "",
    ]

    def add_arguments(self, parser):
        """Add command arguments."""
        parser.add_argument(
            "--count",
            type=int,
            default=15,
            help="Number of users to create (default: 15)",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear existing sample users before creating new ones",
        )

    def handle(self, *args, **options):
        """Execute the command."""
        count = options["count"]

        if options["clear"]:
            self.stdout.write("Clearing existing users...")
            # Delete users with user role (except superusers)
            deleted_count = User.objects.filter(role=User.Role.USER, is_superuser=False).delete()[0]
            self.stdout.write(self.style.WARNING(f"Deleted {deleted_count} existing users"))

        self.stdout.write(f"Creating {count} sample users...")

        created_users = []
        for i in range(count):
            user, profile = self._create_user(i)
            created_users.append(user)
            self.stdout.write(f"  Created: {user.get_full_name()} ({user.email})")

        # Create 1 admin and 1 staff for testing
        admin = self._create_staff_user("admin", User.Role.ADMIN)
        staff = self._create_staff_user("staff", User.Role.STAFF)

        self.stdout.write(
            self.style.SUCCESS(
                f"\nSuccessfully created {len(created_users)} users, "
                f"1 admin ({admin.email}), and 1 staff ({staff.email})"
            )
        )

    def _create_user(self, index: int) -> tuple[User, Profile]:
        """Create a single user with profile."""
        first_name = random.choice(self.FIRST_NAMES)
        last_name = random.choice(self.LAST_NAMES)

        # Generate unique email
        email = f"{first_name.lower()}.{last_name.lower()}_{index}@example.com"

        # Random city
        city, postal_code, country = random.choice(self.CITIES)

        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password="testpass123",
            first_name=first_name,
            last_name=last_name,
            phone_number=f"+1 555 {random.randint(100, 999)} {random.randint(1000, 9999)}",
            role=User.Role.USER,
            status=User.Status.VALIDATED,
            preferred_language=random.choice(["en", "fr"]),
        )

        # Create profile
        profile = Profile.objects.create(
            user=user,
            address=f"{random.randint(1, 999)} {random.choice(['Main St', 'Oak Ave', 'Park Blvd', 'First St', 'Second Ave'])}",
            postal_code=postal_code,
            city=city,
            country=country,
            bio=random.choice(self.BIOS),
        )

        return user, profile

    def _create_staff_user(self, username: str, role: str) -> User:
        """Create a staff user (admin or staff)."""
        email = f"{username}@example.com"

        # Check if user already exists
        user, created = User.objects.get_or_create(
            username=email,
            defaults={
                "email": email,
                "first_name": username.capitalize(),
                "last_name": "User",
                "phone_number": "+1 555 000 0000",
                "role": role,
                "status": User.Status.VALIDATED,
                "is_staff": True,
                "is_superuser": role == User.Role.ADMIN,
            },
        )

        if created:
            user.set_password("testpass123")
            user.save()

        return user
