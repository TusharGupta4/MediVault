from django.db import models

from patients.models import Patient
from doctors.models import Doctor


class Report(models.Model):

    REPORT_TYPES = [
        ("BLOOD_TEST", "Blood Test"),
        ("MRI", "MRI"),
        ("XRAY", "X-Ray"),
        ("CT_SCAN", "CT Scan"),
        ("ECG", "ECG"),
        ("OTHER", "Other"),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    uploaded_by_patient = models.BooleanField(
        default=False
    )

    uploaded_by_doctor = models.BooleanField(
        default=False
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    report_type = models.CharField(
        max_length=50,
        choices=REPORT_TYPES
    )

    title = models.CharField(
        max_length=255
    )

    file = models.FileField(
        upload_to="reports/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title