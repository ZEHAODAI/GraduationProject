from django.shortcuts import render, get_object_or_404
from .models import Spot


def home(request):
    spots = Spot.objects.all()

    return render(
        request,
        "travel/home.html",
        {
            "spots": spots
        }
    )


def spot_detail(request, spot_id):
    spot = get_object_or_404(
        Spot,
        id=spot_id
    )

    return render(
        request,
        "travel/spot_detail.html",
        {
            "spot": spot
        }
    )