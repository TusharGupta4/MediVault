from django.urls import path
from .views import (
    PrescriptionView,
    PatientPrescriptionsView
)

urlpatterns = [

    path(
        "",
        PrescriptionView.as_view()
    ),

    path(
        "patient/<int:patient_id>/",
        PatientPrescriptionsView.as_view()
    ),
]