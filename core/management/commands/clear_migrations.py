from pathlib import Path
from django.apps import apps
from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Elimina todos los archivos de migración de las apps locales excepto __init__.py"

    def handle(self, *args, **options):
        base_dir = Path(settings.BASE_DIR).resolve()
        eliminados = 0

        # Recorre todas las apps instaladas en el proyecto
        for app_config in apps.get_app_configs():
            app_path = Path(app_config.path).resolve()

            # Ignora las apps de terceros o nativas de Django que están dentro del entorno virtual
            if any(part in {".venv", "venv", "env", "site-packages"} for part in app_path.parts):
                continue

            migrations_dir = app_path / "migrations"
            if migrations_dir.is_dir():
                for archivo in migrations_dir.iterdir():
                    if (
                        archivo.is_file()
                        and archivo.suffix == ".py"
                        and archivo.name != "__init__.py"
                    ):
                        archivo.unlink()
                        eliminados += 1
                        self.stdout.write(f"Eliminado: {app_config.label}/migrations/{archivo.name}")

        self.stdout.write(
            self.style.SUCCESS(f"Proceso finalizado. {eliminados} archivo(s) eliminado(s).")
        )
