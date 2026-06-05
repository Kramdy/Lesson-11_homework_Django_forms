from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Film",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200, verbose_name="Назва фільму")),
                ("description", models.TextField(verbose_name="Опис фільму")),
                ("release_date", models.DateField(verbose_name="Дата виходу")),
                ("country", models.CharField(max_length=120, verbose_name="Країна")),
                ("poster", models.FileField(upload_to="posters/", verbose_name="Постер")),
                ("slug", models.SlugField(editable=False, max_length=220, unique=True)),
            ],
            options={
                "ordering": ["-release_date", "title"],
            },
        ),
    ]
