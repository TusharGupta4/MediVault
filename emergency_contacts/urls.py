from django.urls import path

from .views import (
    EmergencyContactRequestDetailView,
    EmergencyContactRequestView,
    EmergencyContactView
)

urlpatterns = [

    path(
        "",
        EmergencyContactView.as_view()
    ),

    path(
        "request/",
        EmergencyContactRequestView.as_view()
    ),

    path(
        "request/<int:pk>/",
        EmergencyContactRequestDetailView.as_view()
    ),

]