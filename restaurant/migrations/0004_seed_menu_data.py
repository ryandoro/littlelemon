from django.db import migrations


MENU_ITEMS = [
    {
        "name": "Greek Salad",
        "price": 12,
        "description": "Our famous Greek salad of crispy lettuce, peppers, olives, and our Chicago-style feta cheese. Garnished with crispy onion and salty capers.",
    },
    {
        "name": "Grilled Fish",
        "price": 9,
        "description": "The fish is swiftly grilled over medium- or high-heat coals or over medium- or high-heat gas grill burners. Thinner fillets and steaks are grilled over direct fire.",
    },
    {
        "name": "Bruschetta",
        "price": 11,
        "description": "An Italian antipasto called bruschetta is made of grilled bread that has been smeared with garlic and seasoned with salt and olive oil.",
    },
    {
        "name": "Lemon dessert",
        "price": 7,
        "description": "This cake is adored not only for its flavor but also for its texture and simplicity.",
    },
]


def seed_menu_data(apps, schema_editor):
    Menu = apps.get_model("restaurant", "Menu")

    for item in MENU_ITEMS:
        Menu.objects.update_or_create(
            name=item["name"],
            defaults={
                "price": item["price"],
                "description": item["description"],
            },
        )


def remove_seed_menu_data(apps, schema_editor):
    Menu = apps.get_model("restaurant", "Menu")
    Menu.objects.filter(name__in=[item["name"] for item in MENU_ITEMS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("restaurant", "0003_alter_menu_description"),
    ]

    operations = [
        migrations.RunPython(seed_menu_data, remove_seed_menu_data),
    ]
