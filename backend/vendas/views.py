from rest_framework import viewsets

from .models import Compra, CompraNumero
from .serializers import (
    CompraSerializer,
    CompraNumeroSerializer,
)


class CompraViewSet(viewsets.ModelViewSet):

    queryset = Compra.objects.all()
    serializer_class = CompraSerializer


class CompraNumeroViewSet(viewsets.ModelViewSet):

    queryset = CompraNumero.objects.all()
    serializer_class = CompraNumeroSerializer