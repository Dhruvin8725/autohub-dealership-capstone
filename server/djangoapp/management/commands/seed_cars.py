import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from djangoapp.models import CarMake, CarModel


class Command(BaseCommand):
    help = "Populate car makes and models"

    @transaction.atomic
    def handle(self, *args, **options):
        path = Path(settings.BASE_DIR) / "database/data/car_records.json"

        with path.open() as file:
            records = json.load(file)["cars"]

        for car in records:
            make, _ = CarMake.objects.get_or_create(
                name=car["make"],
                defaults={
                    "description": car["make"] + " vehicles"
                }
            )

            CarModel.objects.update_or_create(
                car_make=make,
                name=car["model"],
                year=car["year"],
                dealer_id=car["dealer_id"],
                defaults={
                    "type": car["bodyType"],
                    "mileage": car["mileage"]
                }
            )

        self.stdout.write(self.style.SUCCESS(
            f"Car makes: {CarMake.objects.count()}"
        ))
        self.stdout.write(self.style.SUCCESS(
            f"Car models: {CarModel.objects.count()}"
        ))
