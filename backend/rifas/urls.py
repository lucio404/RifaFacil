from django.urls import include, path

from rest_framework.routers import DefaultRouter

from .views import (
    RifaViewSet,
    PremioViewSet,
    NumeroViewSet,
)

router = DefaultRouter()

router.register("rifas", RifaViewSet)
router.register("premios", PremioViewSet)
router.register("numeros", NumeroViewSet)

urlpatterns = router.urls