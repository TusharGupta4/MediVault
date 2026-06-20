from django.db import models

from patients.models import Patient
from doctors.models import Doctor


class Prescription(models.Model):

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="prescriptions"
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="prescriptions"
    )

    title = models.CharField(
        max_length=255
    )

    notes = models.TextField(
        blank=True
    )

    file = models.FileField(
        upload_to="prescriptions/"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title