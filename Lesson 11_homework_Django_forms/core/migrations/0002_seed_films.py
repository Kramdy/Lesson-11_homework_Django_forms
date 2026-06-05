from django.db import migrations


def seed_films(apps, schema_editor):
    Film = apps.get_model("core", "Film")

    films = [
        {
            "title": "Lilo & Stitch",
            "description": "Сімейний пригодницький фільм про самотню дівчинку Ліло та непередбачуваного прибульця Стіча, який поступово стає частиною її родини.",
            "release_date": "2025-05-23",
            "country": "USA",
            "poster": "seed_posters/lilo-and-stitch.svg",
            "slug": "lilo-stitch",
        },
        {
            "title": "Thunderbolts*",
            "description": "Команда антигероїв Marvel отримує небезпечну місію, яка змушує кожного з них зіткнутися зі своїм минулим.",
            "release_date": "2025-05-02",
            "country": "USA",
            "poster": "seed_posters/thunderbolts.svg",
            "slug": "thunderbolts",
        },
        {
            "title": "How to Train Your Dragon",
            "description": "Оновлена пригодницька історія про Гикавку, Беззубика та пошук миру між людьми й драконами.",
            "release_date": "2025-06-13",
            "country": "USA",
            "poster": "seed_posters/how-to-train-your-dragon.svg",
            "slug": "how-to-train-your-dragon",
        },
        {
            "title": "The Boy and the Heron",
            "description": "Фентезійна драма Хаяо Міядзакі про хлопця Махіто, який потрапляє у дивовижний світ між пам'яттю, втратою та надією.",
            "release_date": "2023-07-14",
            "country": "Japan",
            "poster": "seed_posters/the-boy-and-the-heron.svg",
            "slug": "the-boy-and-the-heron",
        },
        {
            "title": "Death Note",
            "description": "Культове аніме-трилер про зошит смерті, геніального школяра Лайта Ягамі та інтелектуальне протистояння з детективом L.",
            "release_date": "2006-10-04",
            "country": "Japan",
            "poster": "seed_posters/death-note.svg",
            "slug": "death-note",
        },
    ]

    for film in films:
        Film.objects.update_or_create(slug=film["slug"], defaults=film)


def unseed_films(apps, schema_editor):
    Film = apps.get_model("core", "Film")
    Film.objects.filter(
        slug__in=[
            "lilo-stitch",
            "thunderbolts",
            "how-to-train-your-dragon",
            "the-boy-and-the-heron",
            "death-note",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0001_initial")]

    operations = [migrations.RunPython(seed_films, unseed_films)]
