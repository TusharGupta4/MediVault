from rest_framework import serializers

from .models import (
    EmergencyContactRemovalRequest,
    EmergencyContactRequest,
    EmergencyContact
)

# Serializer for EmergencyContactRequest model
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

# Serializer for EmergencyContact model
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
        
# Serializer for EmergencyContactRemovalRequest model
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

#        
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
        
        
class EmergencyContactRemovalRequestSerializer(
    serializers.ModelSerializer
):

    patient_name = serializers.CharField(
        source="emergency_contact.patient.full_name",
        read_only=True
    )

    contact_email = serializers.EmailField(
        source="emergency_contact.contact_user.email",
        read_only=True
    )

    class Meta:

        model = EmergencyContactRemovalRequest

        fields = [
            "id",
            "patient_name",
            "contact_email",
            "status",
            "created_at"
        ]