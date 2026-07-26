from rest_framework.routers import DefaultRouter

from .views import ComentarioViewSet

router = DefaultRouter()

router.register(
    "comentarios",
    ComentarioViewSet
)

urlpatterns = router.urls