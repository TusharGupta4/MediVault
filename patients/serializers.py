from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Patient

        fields = [
            "id",
            "full_name",
            "date_of_birth",
            "gender",
            "blood_group",
            "phone_number",
            "address",
            "emergency_contact"
        ]
        
class PatientSearchSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(
        source="user.email",
        read_only=True
    )

    class Meta:

        model = Patient

        fields = [
            "id",
            "full_name",
            "email"
        ]