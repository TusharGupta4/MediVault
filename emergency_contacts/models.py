from django.db import models

from patients.models import Patient
from authentication.models import User

# Model for emergency contact requests
class EmergencyContactRequest(models.Model):

    RELATION_CHOICES = [
        ("FATHER", "Father"),
        ("MOTHER", "Mother"),
        ("BROTHER", "Brother"),
        ("SISTER", "Sister"),
        ("SPOUSE", "Spouse"),
        ("FRIEND", "Friend"),
        ("OTHER", "Other"),
    ]

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("ACCEPTED", "Accepted"),
        ("REJECTED", "Rejected"),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="emergency_contact_requests"
    )

    contact_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="incoming_emergency_requests"
    )

    relation = models.CharField(
        max_length=20,
        choices=RELATION_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.patient.full_name} -> "
            f"{self.contact_user.email}"
        )

# model for emergency contacts
class EmergencyContact(models.Model):

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="emergency_contacts"
    )

    contact_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="emergency_patients"
    )

    relation = models.CharField(
        max_length=20,
        choices=EmergencyContactRequest.RELATION_CHOICES
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.patient.full_name} - "
            f"{self.contact_user.email}"
        )

# Model for emergency contact removal requests        
class EmergencyContactRemovalRequest(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    ]

    emergency_contact = models.ForeignKey(
        EmergencyContact,
        on_delete=models.CASCADE,
        related_name="removal_requests"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"Removal Request - "
            f"{self.emergency_contact.patient.full_name}"
        )