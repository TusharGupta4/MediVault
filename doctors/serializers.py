from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor

        fields = [
            "id",
            "full_name",
            "specialization",
            "hospital_name",
            "experience_years",
            "phone_number",
            "license_number",
            "address"
        ]
        
class DoctorSearchSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Doctor

        fields = [
            "id",
            "full_name",
            "specialization",
            "hospital_name",
            "experience_years"
        ]