from rest_framework import serializers

from .models import (
    EmergencyContactRequest,
    EmergencyContact
)


class EmergencyContactRequestSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = EmergencyContactRequest

        fields = [
            "id",
            "patient",
            "contact_user",
            "relation",
            "status",
            "created_at"
        ]

        read_only_fields = [
            "patient",
            "contact_user",
            "status",
            "created_at"
        ]


class EmergencyContactSerializer(
    serializers.ModelSerializer
):

    contact_email = serializers.EmailField(
        source="contact_user.email",
        read_only=True
    )

    class Meta:

        model = EmergencyContact

        fields = [
            "id",
            "contact_email",
            "relation",
            "created_at"
        ]
        
class IncomingEmergencyRequestSerializer(
    serializers.ModelSerializer
):

    patient_name = serializers.CharField(
        source="patient.full_name",
        read_only=True
    )

    class Meta:

        model = EmergencyContactRequest

        fields = [
            "id",
            "patient_name",
            "relation",
            "status",
            "created_at"
        ]
        
class PatientEmergencyContactSerializer(
    serializers.ModelSerializer
):

    email = serializers.EmailField(
        source="contact_user.email",
        read_only=True
    )

    class Meta:

        model = EmergencyContact

        fields = [
            "id",
            "email",
            "relation",
            "created_at"
        ]
        
class EmergencyContactPatientSerializer(
    serializers.ModelSerializer
):

    patient_name = serializers.CharField(
        source="patient.full_name",
        read_only=True
    )

    class Meta:

        model = EmergencyContact

        fields = [
            "id",
            "patient_name",
            "relation",
            "created_at"
        ]