from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Elimina todos los archivos de migración excepto __init__.py"

    def handle(self, *args, **options):
        base_dir = Path(settings.BASE_DIR)
        eliminados = 0

        # Busca recursivamente carpetas llamadas 'migrations'
        for migrations_dir in base_dir.rglob("migrations"):
            # Ignora el entorno virtual u otras carpetas ocultas
            if any(part.startswith(".") or part == "venv" for part in migrations_dir.parts):
                continue

            if migrations_dir.is_dir():
                for archivo in migrations_dir.iterdir():
                    if archivo.is_file() and archivo.suffix == ".py" and archivo.name != "__init__.py":
                        archivo.unlink()
                        eliminados += 1
                        self.stdout.write(f"Eliminado: {archivo.relative_to(base_dir)}")

        self.stdout.write(
            self.style.SUCCESS(f"Proceso finalizado. {eliminados} archivo(s) eliminado(s).")
        )
