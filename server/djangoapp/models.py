from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class CarMake(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class CarModel(models.Model):
    CAR_TYPES = [
        ("Sedan", "Sedan"),
        ("SUV", "SUV"),
        ("Wagon", "Wagon"),
        ("Hatchback", "Hatchback"),
        ("Coupe", "Coupe"),
        ("Convertible", "Convertible"),
        ("Minivan", "Minivan"),
        ("Truck", "Truck"),
    ]

    car_make = models.ForeignKey(
        CarMake, on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=30, choices=CAR_TYPES)
    year = models.IntegerField(
        validators=[
            MinValueValidator(2015),
            MaxValueValidator(2023)
        ]
    )
    dealer_id = models.IntegerField()
    mileage = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.car_make.name} {self.name} ({self.year})"
