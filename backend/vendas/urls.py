from rest_framework.routers import DefaultRouter

from .views import (
    CompraViewSet,
    CompraNumeroViewSet,
)

router = DefaultRouter()

router.register("compras", CompraViewSet)
router.register("compra-numeros", CompraNumeroViewSet)

urlpatterns = router.urls