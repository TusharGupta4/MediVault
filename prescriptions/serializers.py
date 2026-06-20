from rest_framework import serializers
from .models import Prescription

class PrescriptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Prescription

        fields = [
            "id",
            "patient",
            "doctor",
            "title",
            "notes",
            "file",
            "created_at"
        ]

        read_only_fields = [
            "doctor",
            "created_at"
        ]