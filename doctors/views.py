from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Doctor
from .serializers import DoctorSearchSerializer, DoctorSerializer


class DoctorProfileView(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):

        try:
            doctor = request.user.doctor_profile

        except Doctor.DoesNotExist:

            return Response(
                {"error": "Profile not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = DoctorSerializer(
            doctor
        )

        return Response(
            serializer.data
        )

    def post(self, request):

        if request.user.role != "DOCTOR":

            return Response(
                {"error": "Only doctors can create profiles"},
                status=status.HTTP_403_FORBIDDEN
            )
            
        # Check if the doctor profile already exists for the user
        if hasattr(request.user, "doctor_profile"):

            return Response(
                {"error": "Profile already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = DoctorSerializer(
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
        
class DoctorSearchView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != "PATIENT":

            return Response(
                {
                    "error": "Only patients can search doctors"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        doctors = Doctor.objects.all()

        name = request.query_params.get(
            "name"
        )

        specialization = request.query_params.get(
            "specialization"
        )

        if name:

            doctors = doctors.filter(
                full_name__icontains=name
            )

        if specialization:

            doctors = doctors.filter(
                specialization=specialization
            )

        serializer = DoctorSearchSerializer(
            doctors,
            many=True
        )

        return Response(
            serializer.data
        )