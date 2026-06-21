from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from access_requests.models import AccessRequest
from .models import Patient
from .serializers import PatientSearchSerializer, PatientSerializer
from django.db.models import Q

class PatientProfileView(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):

        try:
            patient = request.user.patient_profile

        except Patient.DoesNotExist:

            return Response(
                {"error": "Profile not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = PatientSerializer(patient)

        return Response(serializer.data)

    def post(self, request):

        if request.user.role != "PATIENT":

            return Response(
                {"error": "Only patients can create profiles"},
                status=status.HTTP_403_FORBIDDEN
            )
            
        if hasattr(request.user, "patient_profile"):
            return Response(
                {
                    "error": "Profile already exists"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = PatientSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                user=request.user
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
            
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        

#this view is for doctor to see patient profile if patient has approved the request sent by doctor
class PatientDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):

        if request.user.role != "DOCTOR":

            return Response(
                {
                    "error": "Only doctors can view patient profiles"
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

        try:

            patient = Patient.objects.get(
                id=patient_id
            )

        except Patient.DoesNotExist:

            return Response(
                {
                    "error": "Patient not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = PatientSerializer(
            patient
        )

        return Response(
            serializer.data
        )
        
class PatientSearchView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != "DOCTOR":

            return Response(
                {
                    "error": "Only doctors can search patients"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        query = request.query_params.get(
            "q",
            ""
        )
        
        if not query:

            return Response(
                {
                    "error": "Search query is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        patients = Patient.objects.filter(
            Q(full_name__icontains=query) |
            Q(user__email__icontains=query)
        )

        serializer = PatientSearchSerializer(
            patients,
            many=True
        )

        return Response(
            serializer.data
        )