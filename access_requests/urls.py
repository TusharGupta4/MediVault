from django.urls import path

from .views import (
    AccessRequestView,
    AccessRequestDetailView,
    DoctorAccessHistoryView
)

urlpatterns = [

    path(
        "",
        AccessRequestView.as_view()
    ),

    path(
        "history/",
        DoctorAccessHistoryView.as_view()
    ),

    path(
        "<int:pk>/",
        AccessRequestDetailView.as_view()
    ),
]