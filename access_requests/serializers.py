from rest_framework import serializers
from .models import AccessRequest


class AccessRequestSerializer(serializers.ModelSerializer):

    class Meta:

        model = AccessRequest

        fields = [
            "id",
            "patient",
            "doctor",
            "status",
            "approved_by",
            "approved_at",
            "ended_at",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "doctor",
            "status",
            "approved_by",
            "approved_at",
            "ended_at",
            "created_at",
            "updated_at"
        ]
        

class DoctorAccessHistorySerializer(serializers.ModelSerializer):

    patient_id = serializers.IntegerField(
        source="patient.id",
        read_only=True
    )

    patient_name = serializers.CharField(
        source="patient.full_name",
        read_only=True
    )

    class Meta:

        model = AccessRequest

        fields = [
            "id",
            "patient_id",
            "patient_name",
            "status",
            "approved_by",
            "created_at",
            "approved_at",
            "ended_at"
        ]