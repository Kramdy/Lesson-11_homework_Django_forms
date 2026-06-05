from django.urls import path

from . import views


urlpatterns = [
    path("", views.home_page, name="homePage"),
    path("films/add/", views.add_film_page, name="addFilmPage"),
    path("films/<slug:slug>/", views.film_detail_page, name="filmDetailPage"),
]
