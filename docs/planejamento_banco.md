
# Planejamento Inicial do Banco de Dados - RifaFácil

## Entidades identificadas

- Usuário
# todas as unidades que utilizam o sistema.
# unica entidade de usuarios, diferencia perfis através de um campo de tipo de usuario
- Usuário - Atributos -
# id . nome . email . senha . telefone . 
# tipo_usuario (Organizador, Vendedor ou Comprador) . data_cadastro . ativo .

- Rifa
# campanha de arrecadacao criada por um Organizador
Rifa - Atributos -
# id . titulo . descricao . regulamento . imagem_principal . valor_numero . quantidade_numeros . data_criacao . data_sorteio . status . 
# organizador (FK - Usuario) . 

- Prêmio
# associado a determinada rifa
- Prêmio - Atributos -
# id . nome . descricao . imagem . posicao . rifa (FK) .

- Número
# cada numero disponivel para venda
- Número - Atributos -
# id . numero . status . rifa (FK) .
status possiveis: 
# disponivel . reservado . pago . cancelado . sorteado .

- Compra
# realizada por um participante
- Compra - Atributos -
# id . comprador (FK - Usuario) . data_compra . valor_total . status
status possiveis: 
# aguardando pagamento . em analise . confimada . cancelada . 

- Pagamento
# pagamento referente a uma compra
- Pagamento - Atributos -
# id . compra (FK) . comprovante . data_pagamento . valor_pago . status

- Comentário
# feitos pelos participantes de cada rifa
- Comentário - Atributos -
# id . usuario (FK) . rifa (FK) . comentario . data . aprovado . 

## Relacionamentos

- Um usuário (Organizador) cria várias rifas. (1:N)

- Uma rifa possui vários prêmios. (1:N)

- Uma rifa possui vários números. (1:N)

- Um usuário pode realizar várias compras. (1.N)

- Uma compra pode conter vários números. (1:N)

- Uma compra contém um pagamento. (1:1)

- Um usuário pode fazer vários comentários. (1:N)

- Cada comentário pertence a uma rifa. (1:N)