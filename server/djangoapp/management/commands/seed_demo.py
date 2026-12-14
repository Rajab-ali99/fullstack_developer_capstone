import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from djangoapp.models import CarMake, CarModel

class Command(BaseCommand):
    help = "Create repeatable local demo data and assessment accounts."

    def handle(self, *args, **kwargs):
        data = {
            "Toyota": ["Camry", "Corolla", "RAV4"],
            "Honda": ["Civic", "Accord", "CR-V"],
            "Ford": ["Mustang", "F-150", "Escape"],
            "Tesla": ["Model 3", "Model Y"],
            "BMW": ["3 Series", "5 Series", "X5"],
        }
        for make_name, models in data.items():
            make, _ = CarMake.objects.get_or_create(name=make_name)
            for model_name in models:
                CarModel.objects.get_or_create(name=model_name, make=make, year=2024)
        demo_user, created = User.objects.get_or_create(
            username="demo", defaults={"email": "demo@bestcars.example",
                                       "first_name": "Demo", "last_name": "Customer"})
        if created:
            demo_user.set_password(os.getenv("DEMO_USER_PASSWORD", "DemoPass123!"))
            demo_user.save()
        root_user, created = User.objects.get_or_create(
            username="root", defaults={"email": "admin@bestcars.example", "is_staff": True, "is_superuser": True})
        if created:
            root_user.set_password(os.getenv("DEMO_ADMIN_PASSWORD", "RootPass123!"))
            root_user.save()
        self.stdout.write(self.style.SUCCESS(
            "Demo data ready. Local demo login: demo / DemoPass123!; admin: root / RootPass123!"))
