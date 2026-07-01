from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path(
        "spot/<int:spot_id>/",
        views.spot_detail,
        name="spot_detail",
    ),
]