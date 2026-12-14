from django.core.management.base import BaseCommand
from djangoapp.models import CarMake, CarModel
class Command(BaseCommand):
    help = "Create sample car makes and models for the capstone demo."
    def handle(self, *args, **kwargs):
        data = {"Toyota": ["Camry", "Corolla", "RAV4"], "Honda": ["Civic", "Accord", "CR-V"],
                "Ford": ["Mustang", "F-150", "Escape"], "Tesla": ["Model 3", "Model Y"]}
        for make_name, models in data.items():
            make, _ = CarMake.objects.get_or_create(name=make_name)
            for model_name in models:
                CarModel.objects.get_or_create(name=model_name, make=make, year=2024)
        self.stdout.write(self.style.SUCCESS("Demo car makes and models are ready."))
