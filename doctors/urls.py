from django.urls import path
from .views import DoctorProfileView, DoctorSearchView

urlpatterns = [
    path(
        "profile/",
        DoctorProfileView.as_view()
    ),

    path(
        "search/",
        DoctorSearchView.as_view()
    ),
]