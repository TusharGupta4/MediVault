from rest_framework import serializers
from .models import Report


class ReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = Report

        fields = "__all__"
        extra_kwargs = {
            "patient": {"required": False}
        }

        read_only_fields = [
            "doctor",
            "uploaded_by_patient",
            "uploaded_by_doctor",
            "uploaded_at"
        ]