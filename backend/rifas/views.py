from rest_framework import viewsets

from .models import Rifa, Premio, Numero
from .serializers import (
    RifaSerializer,
    PremioSerializer,
    NumeroSerializer,
)


class RifaViewSet(viewsets.ModelViewSet):

    queryset = Rifa.objects.all()
    serializer_class = RifaSerializer


class PremioViewSet(viewsets.ModelViewSet):

    queryset = Premio.objects.all()
    serializer_class = PremioSerializer


class NumeroViewSet(viewsets.ModelViewSet):

    queryset = Numero.objects.all()
    serializer_class = NumeroSerializer