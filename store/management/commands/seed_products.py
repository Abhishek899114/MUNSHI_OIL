from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = "Create the initial Munshi mustard oil product if it does not exist."

    def handle(self, *args, **options):
        product, created = Product.objects.get_or_create(
            name="Munshi Black Itrefine Mustard Oil",
            size_label="1 Litre",
            defaults={
                "description": "Kacchi Ghani mustard oil",
                "net_weight": "910g",
                "price": None,
                "is_available": True,
            },
        )
        self.stdout.write(self.style.SUCCESS("Initial product created." if created else "Initial product already exists."))
