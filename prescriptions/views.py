from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Prescription
from .serializers import PrescriptionSerializer
from access_requests.models import AccessRequest
from patients.models import Patient

#this view is for doctors to create prescriptions for patients, and for both doctors and patients to view prescriptions. Doctors can only view prescriptions they have created, while patients can only view prescriptions created for them.
class PrescriptionView(APIView):

    permission_classes = [IsAuthenticated]
    
    #this post method is for doctors to create prescriptions for patients, but only if they have been granted access by the patient. 
    def post(self, request):

        if request.user.role != "DOCTOR":

            return Response(
                {"error": "Only doctors can create prescriptions"},
                status=status.HTTP_403_FORBIDDEN
            )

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
            
            
        serializer = PrescriptionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                doctor=request.user.doctor_profile
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    #this get method is for both doctors and patients to view prescriptions. Doctors can only view prescriptions they have created, while patients can only view prescriptions created for them.
    def get(self, request):

        if request.user.role == "DOCTOR":

            prescriptions = Prescription.objects.filter(
                doctor=request.user.doctor_profile
            )

        elif request.user.role == "PATIENT":

            prescriptions = Prescription.objects.filter(
                patient=request.user.patient_profile
            )

        else:

            return Response(
                {"error": "Invalid role"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = PrescriptionSerializer(
            prescriptions,
            many=True
        )

        return Response(
            serializer.data
        )
        
#this view is for doctors to view prescriptions of a specific patient, given that they have access granted by the patient.
class PatientPrescriptionsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):

        if request.user.role != "DOCTOR":

            return Response(
                {
                    "error": "Only doctors can view patient prescriptions"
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

        prescriptions = Prescription.objects.filter(
            patient_id=patient_id
        )

        serializer = PrescriptionSerializer(
            prescriptions,
            many=True
        )

        return Response(
            serializer.data
        )