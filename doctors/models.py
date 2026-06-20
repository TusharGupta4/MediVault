from django.db import models
from authentication.models import User


class Doctor(models.Model):

    SPECIALIZATION_CHOICES = [
        ("GENERAL", "General Physician"),
        ("CARDIOLOGY", "Cardiologist"),
        ("DERMATOLOGY", "Dermatologist"),
        ("NEUROLOGY", "Neurologist"),
        ("ORTHOPEDICS", "Orthopedic"),
        ("PEDIATRICS", "Pediatrician"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="doctor_profile"
    )

    full_name = models.CharField(
        max_length=255
    )

    specialization = models.CharField(
        max_length=50,
        choices=SPECIALIZATION_CHOICES
    )

    hospital_name = models.CharField(
        max_length=255
    )

    experience_years = models.PositiveIntegerField()

    phone_number = models.CharField(
        max_length=15
    )

    license_number = models.CharField(
        max_length=100,
        unique=True
    )

    address = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.full_name