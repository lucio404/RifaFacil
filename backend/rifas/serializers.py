from rest_framework import serializers
from .models import Rifa, Premio, Numero


class RifaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Rifa
        fields = "__all__"


class PremioSerializer(serializers.ModelSerializer):

    class Meta:
        model = Premio
        fields = "__all__"


class NumeroSerializer(serializers.ModelSerializer):

    class Meta:
        model = Numero
        fields = "__all__"