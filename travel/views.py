from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from .models import Spot


def home(request):
    query = request.GET.get("q")

    if query:
        spots = Spot.objects.filter(
            Q(name__icontains=query) |
            Q(prefecture__icontains=query) |
            Q(category__icontains=query) |
            Q(description__icontains=query)
        )
    else:
        spots = Spot.objects.all()

    return render(
        request,
        "travel/home.html",
        {
            "spots": spots,
            "query": query,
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