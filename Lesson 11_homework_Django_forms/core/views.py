from django.shortcuts import get_object_or_404, redirect, render

from .forms import FilmForm
from .models import Film


def home_page(request):
    return render(
        request,
        "home.html",
        {
            "films": Film.objects.all(),
        },
    )


def add_film_page(request):
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES)
        if form.is_valid():
            film = form.save()
            return redirect("filmDetailPage", slug=film.slug)
    else:
        form = FilmForm()

    return render(
        request,
        "film_form.html",
        {
            "form": form,
        },
    )


def film_detail_page(request, slug):
    film = get_object_or_404(Film, slug=slug)
    return render(
        request,
        "film_detail.html",
        {
            "film": film,
        },
    )
