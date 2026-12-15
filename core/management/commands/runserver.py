import os

import MySQLdb
from django.conf import settings
from django.contrib.staticfiles.management.commands.runserver import (
  Command as BaseRunserverCommand,
)


class Command(BaseRunserverCommand):
  def handle(self, *args, **options):
      if os.environ.get("RUN_MAIN") != "true":
        self.crear_base_de_datos_si_no_existe()
      super().handle(*args, **options)

  def crear_base_de_datos_si_no_existe(self):
      db_config = settings.DATABASES["default"]

      # Solo ejecutar si el motor es MySQL/MariaDB
      if "mysql" not in db_config["ENGINE"]:
          return

      db_name = db_config["NAME"]

      try:
          # Conectamos al servidor sin seleccionar ninguna base de datos
          conn = MySQLdb.connect(
              host=db_config.get("HOST") or "127.0.0.1",
              port=int(db_config.get("PORT") or 3306),
              user=db_config["USER"],
              passwd=db_config["PASSWORD"],
              charset="utf8mb4",
          )
          cursor = conn.cursor()
          cursor.execute(
              f"CREATE DATABASE IF NOT EXISTS `{db_name}` "
              f"CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
          )
          cursor.close()
          conn.close()
          self.stdout.write(
              f"Base de datos '{db_name}' verificada/creada."
          )
      except Exception as e:
          self.stderr.write(
              f"No se pudo verificar/crear la BD: {e}"
          )