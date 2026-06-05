from django.contrib import admin

from .models import Film


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ("title", "country", "release_date")
    search_fields = ("title", "country")
    prepopulated_fields = {}
