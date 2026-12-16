# core/management/commands/runserver.py
from django.conf import settings
from django.contrib.auth import get_user_model
from django_extensions.management.commands.runserver_plus import Command as RunserverCommand
from django.db.utils import OperationalError, ProgrammingError


class Command(RunserverCommand):
    def inner_run(self, *args, **options):
        if settings.DEBUG:
            self._crear_superuser_prueba()
        super().inner_run(*args, **options)

    def _crear_superuser_prueba(self):
        User = get_user_model()
        username = "admin"
        email = "admin@ejemplo.com"
        password = "admin"

        try:
            if not User.objects.filter(username=username).exists():
                User.objects.create_superuser(
                    username=username,
                    email=email,
                    password=password,
                )
                self.stdout.write(
                    self.style.SUCCESS(f"✔ Superusuario de prueba creado ({username} / {password})")
                )
        except (OperationalError, ProgrammingError):
            # Evita errores si aún no has corrido 'migrate' tras borrar la BD
            pass
