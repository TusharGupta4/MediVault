from django.urls import path

from .views import (
    ReportView,
    PatientReportsView
)

urlpatterns = [

    path(
        "",
        ReportView.as_view()
    ),

    path(
        "patient/<int:patient_id>/",
        PatientReportsView.as_view()
    ),
]