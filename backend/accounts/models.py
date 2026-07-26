from django.db import models

# Create your models here.

class Usuario(models.Model):
    nome = models.CharField(max_length=150)

    email = models.EmailField(unique=True) # evita dois usuarios com mesmo e-mail

    telefone = models.CharField(max_length=20)

    tipo_usuario = models.CharField(max_length=20)

    ativo = models.BooleanField(default=True) # boleano se está sim ativo ou não ativo

    data_cadastro = models.DateTimeField(auto_now_add=True) # ao se cadastrar, irá gravar o momento na linha do tempo

    def __str__(self):
        return self.nome # mostra o nome do usuario