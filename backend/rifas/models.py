from django.db import models

# Create your models here. ''Banco de Dados''
from accounts.models import Usuario 
#importa Usuario da pasta accounts/ para ForeignKey

class Rifa(models.Model):
    organizador = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE, # efeito cascata caso usuario seja excluido
        related_name="rifas"
    )

    titulo = models.CharField(max_length=150)
    descricao = models.TextField() #campo de texto
    regulamento = models.TextField()
    imagem_principal = models.CharField(max_length=225, blank=True)
    valor_numero = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_numeros = models.PositiveIntegerField() # inteiro positivo
    status = models.CharField(max_length=30)
    data_criacao = models.DateTimeField(auto_now_add=True) 
    # ao criar uma rifa, grava na linha do tempo
    data_sorteio = models.DateField() 

    def __str__(self):
        return self.titulo # mostra o titulo da rifa

class Premio(models.Model):
    rifa = models.ForeignKey(
        Rifa,
        on_delete=models.CASCADE,
        related_name="premios"
    )

    nome = models.CharField(max_length=150)
    descricao = models.TextField()
    imagem = models.CharField(max_length=225, blank=True)
    valor_estimado = models.DecimalField(max_digits=10, decimal_places=2)
    posicao = models.PositiveIntegerField()

    def __str__(self):
        return self.nome # mostra o nome do premio

class Numero(models.Model):
    rifa = models.ForeignKey(
        Rifa,
        on_delete=models.CASCADE,
        related_name="numeros"
    )

    numero = models.PositiveIntegerField()
    status = models.CharField(max_length=20)
    data_reserva = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return str(self.numero) # mostra o numero da classe