from django.urls import path
from .views import PatientDetailView, PatientProfileView, PatientSearchView

urlpatterns = [

    path(
        "profile/",
        PatientProfileView.as_view()
    ),

    path(
        "search/",
        PatientSearchView.as_view()
    ),

    path(
        "<int:patient_id>/",
        PatientDetailView.as_view()
    ),
]