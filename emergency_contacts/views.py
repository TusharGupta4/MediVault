from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from authentication.models import User
from .models import (
    EmergencyContact,
    EmergencyContactRemovalRequest,
    EmergencyContactRequest
)
from .serializers import (
    EmergencyContactPatientSerializer,
    EmergencyContactRemovalRequestSerializer,
    EmergencyContactRequestSerializer,
    IncomingEmergencyRequestSerializer,
    PatientEmergencyContactSerializer
)


class EmergencyContactRequestView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        if request.user.role != "PATIENT":

            return Response(
                {
                    "error": "Only patients can add emergency contacts"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        email = request.data.get("email")

        relation = request.data.get("relation")

        try:

            contact_user = User.objects.get(
                email=email
            )

        except User.DoesNotExist:

            return Response(
                {
                    "error": "User not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        if contact_user == request.user:

            return Response(
                {
                    "error": "You cannot add yourself"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        already_contact = EmergencyContact.objects.filter(
            patient=request.user.patient_profile,
            contact_user=contact_user
        ).exists()

        if already_contact:

            return Response(
                {
                    "error": "Emergency contact already exists"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        pending_request = EmergencyContactRequest.objects.filter(
            patient=request.user.patient_profile,
            contact_user=contact_user,
            status="PENDING"
        ).exists()

        if pending_request:

            return Response(
                {
                    "error": "Request already pending"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = EmergencyContactRequestSerializer(
            data={
                "relation": relation
            }
        )

        if serializer.is_valid():

            serializer.save(
                patient=request.user.patient_profile,
                contact_user=contact_user
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    def get(self, request):

        requests = EmergencyContactRequest.objects.filter(
            contact_user=request.user,
            status="PENDING"
        )

        serializer = IncomingEmergencyRequestSerializer(
            requests,
            many=True
        )

        return Response(
            serializer.data
        )
        
        
class EmergencyContactRequestDetailView(
    APIView
):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        try:

            emergency_request = (
                EmergencyContactRequest.objects.get(
                    id=pk,
                    contact_user=request.user
                )
            )

        except EmergencyContactRequest.DoesNotExist:

            return Response(
                {
                    "error": "Request not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get(
            "status"
        )

        if new_status not in [
            "ACCEPTED",
            "REJECTED"
        ]:

            return Response(
                {
                    "error": "Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if emergency_request.status != "PENDING":

            return Response(
                {
                    "error": "Request already processed"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        emergency_request.status = new_status

        emergency_request.save()

        if new_status == "ACCEPTED":

            EmergencyContact.objects.create(
                patient=emergency_request.patient,
                contact_user=request.user,
                relation=emergency_request.relation
            )

        serializer = (
            EmergencyContactRequestSerializer(
                emergency_request
            )
        )

        return Response(
            serializer.data
        )

#purpose to show in every patient profile their emergency contact and patient who has added them as emergency contact        
class EmergencyContactView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        my_contacts = []

        patients_added_me = []

        if hasattr(request.user, "patient_profile"):

            contacts = EmergencyContact.objects.filter(
                patient=request.user.patient_profile
            )

            my_contacts = PatientEmergencyContactSerializer(
                contacts,
                many=True
            ).data

        emergency_for = EmergencyContact.objects.filter(
            contact_user=request.user
        )

        patients_added_me = (
            EmergencyContactPatientSerializer(
                emergency_for,
                many=True
            ).data
        )

        return Response(
            {
                "my_emergency_contacts": my_contacts,
                "patients_who_added_me": patients_added_me
            }
        )
        
class EmergencyContactRemovalRequestView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:

            emergency_contact = EmergencyContact.objects.get(
                id=request.data.get("emergency_contact_id"),
                contact_user=request.user
            )

        except EmergencyContact.DoesNotExist:

            return Response(
                {
                    "error": "Emergency contact not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        already_pending = (
            EmergencyContactRemovalRequest.objects.filter(
                emergency_contact=emergency_contact,
                status="PENDING"
            ).exists()
        )

        if already_pending:

            return Response(
                {
                    "error": "Removal request already pending"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        removal_request = (
            EmergencyContactRemovalRequest.objects.create(
                emergency_contact=emergency_contact
            )
        )

        serializer = (
            EmergencyContactRemovalRequestSerializer(
                removal_request
            )
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
        
class EmergencyContactRemovalRequestListView(
    APIView
):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if not hasattr(
            request.user,
            "patient_profile"
        ):

            return Response(
                {
                    "error": "Only patients can view requests"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        requests = (
            EmergencyContactRemovalRequest.objects.filter(
                emergency_contact__patient=
                request.user.patient_profile,
                status="PENDING"
            )
        )

        serializer = (
            EmergencyContactRemovalRequestSerializer(
                requests,
                many=True
            )
        )

        return Response(
            serializer.data
        )
        
class EmergencyContactRemovalRequestDetailView(
    APIView
):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        try:

            removal_request = (
                EmergencyContactRemovalRequest.objects.get(
                    id=pk,
                    emergency_contact__patient=
                    request.user.patient_profile
                )
            )

        except EmergencyContactRemovalRequest.DoesNotExist:

            return Response(
                {
                    "error": "Request not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get(
            "status"
        )

        if new_status not in [
            "APPROVED",
            "REJECTED"
        ]:

            return Response(
                {
                    "error": "Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        removal_request.status = new_status

        removal_request.save()

        if new_status == "APPROVED":

            removal_request.emergency_contact.delete()

        serializer = (
            EmergencyContactRemovalRequestSerializer(
                removal_request
            )
        )

        return Response(
            serializer.data
        )
        
class EmergencyContactDeleteView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        try:

            emergency_contact = (
                EmergencyContact.objects.get(
                    id=pk,
                    patient=request.user.patient_profile
                )
            )

        except EmergencyContact.DoesNotExist:

            return Response(
                {
                    "error": "Emergency contact not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        emergency_contact.delete()

        return Response(
            {
                "message": "Emergency contact removed"
            }
        )