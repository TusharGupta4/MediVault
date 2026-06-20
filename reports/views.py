from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Report
from .serializers import ReportSerializer

from access_requests.models import AccessRequest
from patients.models import Patient

#this view is for both patients and doctors to view their own reports, and for patients to upload reports. Doctors can also upload reports for patients if they have access granted by the patient.
class ReportView(APIView):

    permission_classes = [IsAuthenticated]
    
    #to see the reports of the logged in user, if they are a patient, they will see their own reports, if they are a doctor, they will see the reports of the patients they have added to
    def get(self, request):

        if request.user.role == "PATIENT":

            reports = Report.objects.filter(
                patient=request.user.patient_profile
            )

        elif request.user.role == "DOCTOR":

            reports = Report.objects.filter(
                doctor=request.user.doctor_profile
            )

        else:

            return Response(
                {"error": "Invalid role"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ReportSerializer(
            reports,
            many=True
        )

        return Response(
            serializer.data
        )
        
    #this method allows patients to upload reports for themselves, and doctors to upload reports for patients if they have access granted by the patient.
    def post(self, request):

        if request.user.role == "PATIENT":

            serializer = ReportSerializer(
                data=request.data
            )

            if serializer.is_valid():

                serializer.save(
                    patient=request.user.patient_profile,
                    uploaded_by_patient=True
                )

                return Response(
                    serializer.data,
                    status=status.HTTP_201_CREATED
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        elif request.user.role == "DOCTOR":

            patient_id = request.data.get("patient")

            has_access = AccessRequest.objects.filter(
                patient_id=patient_id,
                doctor=request.user.doctor_profile,
                status="APPROVED"
            ).exists()

            if not has_access:

                return Response(
                    {
                        "error": "Access not granted by patient"
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            serializer = ReportSerializer(
                data=request.data
            )

            if serializer.is_valid():

                serializer.save(
                    doctor=request.user.doctor_profile,
                    uploaded_by_doctor=True
                )

                return Response(
                    serializer.data,
                    status=status.HTTP_201_CREATED
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "error": "Invalid role"
            },
            status=status.HTTP_403_FORBIDDEN
        )
        
#this view is for doctors to view reports of a specific patient, given that they have access granted by the patient.
class PatientReportsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):

        if request.user.role != "DOCTOR":

            return Response(
                {
                    "error": "Only doctors can view patient reports"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        has_access = AccessRequest.objects.filter(
            patient_id=patient_id,
            doctor=request.user.doctor_profile,
            status="APPROVED"
        ).exists()

        if not has_access:

            return Response(
                {
                    "error": "Access not granted by patient"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        reports = Report.objects.filter(
            patient_id=patient_id
        )

        serializer = ReportSerializer(
            reports,
            many=True
        )

        return Response(
            serializer.data
        )