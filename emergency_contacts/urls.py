from django.urls import path

from .views import (
    EmergencyContactRemovalRequestDetailView,
    EmergencyContactRemovalRequestListView,
    EmergencyContactRemovalRequestView,
    EmergencyContactRequestDetailView,
    EmergencyContactRequestView,
    EmergencyContactView,
    EmergencyContactDeleteView
)

urlpatterns = [

    #purpose to show in every patient profile their emergency contact and patient who has added them as emergency contact
    path(
        "",
        EmergencyContactView.as_view()
    ),

    #purpose that patient can send request to other user to add them as emergency contact and emergency contact ko incoming request show hoti hai 
    path(
        "request/",
        EmergencyContactRequestView.as_view()
    ),

    # emergency contact can accept and reject the request sent by patient to add them as emergency contact
    path(
        "request/<int:pk>/",
        EmergencyContactRequestDetailView.as_view()
    ),
    
    # emergency conatct patient s bolta hai mujhe remove kardo
    path(
        "remove-request/",
        EmergencyContactRemovalRequestView.as_view()
    ),

    # list of all emergency contact removal requests
    path(
        "remove-request/list/",
        EmergencyContactRemovalRequestListView.as_view()
    ),

    # patient can approve or reject the request sent by emergency contact to remove them from their profile
    path(
        "remove-request/<int:pk>/",
        EmergencyContactRemovalRequestDetailView.as_view()
    ),

    #patient can remove the emergency contact from their profile directly
    path(
        "<int:pk>/",
        EmergencyContactDeleteView.as_view()
    ),

]