from emergency_contacts.models import EmergencyContact
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import AccessRequest
from .serializers import AccessRequestSerializer, DoctorAccessHistorySerializer

#this view helps us in 2 things first the get one is for patient to see all the requests sent to him and the post one is for doctor to send a request to patient
class AccessRequestView(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):

        if request.user.role != "PATIENT":

            return Response(
                {"error": "Only patients can view requests"},
                status=status.HTTP_403_FORBIDDEN
            )

        requests = AccessRequest.objects.filter(
            patient=request.user.patient_profile
        )

        serializer = AccessRequestSerializer(
            requests,
            many=True
        )

        return Response(
            serializer.data
        )

    def post(self, request):

        if request.user.role != "DOCTOR":
            return Response(
                {"error": "Only doctors can send requests"},
                status=status.HTTP_403_FORBIDDEN
            )

        patient_id = request.data.get("patient")

        existing_request = AccessRequest.objects.filter(
            patient_id=patient_id,
            doctor=request.user.doctor_profile,
            status__in=["PENDING", "APPROVED"]
        ).exists()

        if existing_request:

            return Response(
                {"error": "Request already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = AccessRequestSerializer(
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
        
#this view is for patient to approve or reject the request sent by doctor
class AccessRequestDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        try:

            access_request = AccessRequest.objects.get(
                id=pk
            )

        except AccessRequest.DoesNotExist:

            return Response(
                {"error": "Request not found"},
                status=status.HTTP_404_NOT_FOUND
            )


        is_patient = (
            hasattr(request.user, "patient_profile")
            and access_request.patient
            == request.user.patient_profile
        )

        is_emergency_contact = EmergencyContact.objects.filter(
            patient=access_request.patient,
            contact_user=request.user
        ).exists()


        if not (
            is_patient
            or is_emergency_contact
        ):

            return Response(
                {
                    "error": "You are not authorized"
                },
                status=status.HTTP_403_FORBIDDEN
            )


        new_status = request.data.get("status")

        if new_status not in [
            "APPROVED",
            "REJECTED",
            "REVOKED"
        ]:

            return Response(
                {"error": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Prevent same status update again
        if access_request.status == new_status:

            return Response(
                {
                    "error": f"Request is already {new_status}"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Only APPROVED requests can be revoked
        if (
            new_status == "REVOKED"
            and access_request.status != "APPROVED"
        ):

            return Response(
                {
                    "error": "Only approved access can be revoked"
                },
                status=status.HTTP_400_BAD_REQUEST
            )
            
        
        if (
            access_request.status in ["REJECTED", "REVOKED"]
            and new_status == "APPROVED"
        ):

            return Response(
                {
                    "error": "A new access request must be created"
                },
                status=status.HTTP_400_BAD_REQUEST
            )
            
        if new_status == "APPROVED":

            access_request.status = "APPROVED"

            if is_patient:

                access_request.approved_by = "PATIENT"

            elif is_emergency_contact:

                access_request.approved_by = "EMERGENCY_CONTACT"

            if not access_request.approved_at:

                access_request.approved_at = timezone.now()

        elif new_status == "REJECTED":

            access_request.status = "REJECTED"
            access_request.ended_at = timezone.now()

        elif new_status == "REVOKED":

            access_request.status = "REVOKED"
            access_request.ended_at = timezone.now()

        access_request.save()

        serializer = AccessRequestSerializer(
            access_request
        )

        return Response(
            serializer.data
        )

class DoctorAccessHistoryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != "DOCTOR":

            return Response(
                {
                    "error": "Only doctors can view access history"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        access_requests = AccessRequest.objects.filter(
            doctor=request.user.doctor_profile
        ).order_by("-created_at")

        serializer = DoctorAccessHistorySerializer(
            access_requests,
            many=True
        )

        return Response(
            serializer.data
        )