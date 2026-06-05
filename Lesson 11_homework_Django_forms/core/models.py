from django.db import models
from django.utils.text import slugify


class Film(models.Model):
    title = models.CharField("Назва фільму", max_length=200)
    description = models.TextField("Опис фільму")
    release_date = models.DateField("Дата виходу")
    country = models.CharField("Країна", max_length=120)
    poster = models.FileField("Постер", upload_to="posters/")
    slug = models.SlugField(unique=True, max_length=220, editable=False)

    class Meta:
        ordering = ["-release_date", "title"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title, allow_unicode=True) or "film"
            slug = base_slug
            index = 2
            while Film.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{index}"
                index += 1
            self.slug = slug
        super().save(*args, **kwargs)
