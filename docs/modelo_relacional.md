# Modelo Relacional - Projeto RifaFácil

## Tabela: Usuario

PK:
- id

Campos:
- nome
- email
- senha
- telefone
- tipo_usuario
- data_cadastro
- ativo

---

## Tabela: Rifa

PK:
- id

FK:
- usuario_id

Campos:
- titulo
- descricao
- regulamento
- imagem_principal
- valor_numero
- quantidade_numeros
- status
- data_criacao
- data_sorteio

---

## Tabela: Premio

PK:
- id

FK:
- rifa_id

Campos:
- nome
- descricao
- imagem
- valor_estimado
- posicao

---

## Tabela: Numero

PK:
- id

FK:
- rifa_id

Campos:
- numero
- status
- data_reserva

---

## Tabela: Compra

PK:
- id

FK:
- usuario_id

Campos:
- valor_total
- status_pagamento
- data_compra
- data_pagamento
- comprovante_pix

---

## Tabela: CompraNumero

PK:
- id

FK:
- compra_id
- numero_id

Campos:
- data_associacao

---

## Tabela: Comentario

PK:
- id

FK:
- usuario_id
- rifa_id

Campos:
- texto
- data
- aprovado