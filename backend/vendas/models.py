from django.db import models

# Create your models here.
from accounts.models import Usuario
from rifas.models import Numero

class Compra(models.Model):
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name="compras"
    )

    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    status_pagamento = models.CharField(max_length=30)
    data_compra = models.DateTimeField(auto_now_add=True)
    data_pagamento = models.DateTimeField(null=True, blank=True)
    comprovante_pix = models.CharField(max_length=225, blank=True)

    def __str__(self):
        return f"Compra #{self.id}" # mostra o ID da compra 

class CompraNumero(models.Model):
    compra = models.ForeignKey(
        Compra,
        on_delete=models.CASCADE,
        related_name="itens"
    )

    numero = models.ForeignKey(
        Numero,
        on_delete=models.CASCADE,
        related_name="compras"
    )

    data_associacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Compra {self.compra.id} - Número {self.numero.numero}"