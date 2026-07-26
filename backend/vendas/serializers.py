from rest_framework import serializers
from .models import Compra, CompraNumero


class CompraSerializer(serializers.ModelSerializer):

    class Meta:
        model = Compra
        fields = "__all__"


class CompraNumeroSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompraNumero
        fields = "__all__"