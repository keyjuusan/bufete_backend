from django.urls import path, include
from rest_framework.routers import DefaultRouter

from empleados import views

router = DefaultRouter()
router.register(r"empleados", views.EmpleadosViewSet, basename="empleado")

urlpatterns = [
    path("", include(router.urls)),
]