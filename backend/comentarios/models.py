from django.db import models

# Create your models here.
from accounts.models import Usuario
from rifas.models import Rifa 

class Comentario(models.Model):
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name="comentarios"
    )

    rifa = models.ForeignKey(
        Rifa,
        on_delete=models.CASCADE,
        related_name="comentarios"
    )

    texto = models.TextField()
    data = models.DateTimeField(auto_now_add=True)
    aprovado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.usuario.nome} - {self.rifa.titulo}"