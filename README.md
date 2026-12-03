# Sistema de Controle de Inventário e Empréstimos Comunitários

Projeto Integrador da disciplina Laboratório de Programação.

## Sobre o projeto

O projeto desenvolve um sistema em Python para auxiliar uma comunidade no
controle de ferramentas, equipamentos e outros itens compartilhados.

O sistema permite cadastrar itens e usuários, registrar empréstimos, consultar
a disponibilidade dos itens, executar buscas, ordenar registros e gerar um
ranking e um relatório.

## Problema

O compartilhamento de itens sem um controle organizado dificulta saber quais
objetos estão disponíveis, quem está responsável por cada empréstimo e quando
uma devolução deve ocorrer. Isso pode provocar atrasos, perdas e conflitos entre
os usuários.

## Objetivo geral

Desenvolver um sistema em Python para auxiliar o controle do inventário e dos
empréstimos de itens comunitários, permitindo cadastrar, consultar e acompanhar
a utilização dos objetos compartilhados.

## Funcionalidades atuais

- Cadastro e consulta de itens;
- cadastro e listagem de usuários;
- registro e listagem de empréstimos;
- busca sequencial e busca binária;
- ordenação por inserção;
- ranking dos itens mais emprestados;
- relatório com totais e média de empréstimos;
- relatório por categoria com total de itens, disponibilidade e empréstimos;
- persistência dos dados em arquivo JSON;
- execução pelo terminal.

## Experimento das buscas

Execute `python3 experimento.py` na pasta do projeto para comparar a média de
comparações das buscas sequencial e binária em listas fictícias de 100, 1.000 e
10.000 itens. O experimento usa os algoritmos de `busca_ordenacao.py` e não altera
os dados do sistema.

## Funcionalidades futuras

- Registrar devoluções pelo menu;
- criar uma fila de reservas;
- remover itens, usuários e empréstimos;
- tratar arquivo de dados ausente ou inválido;
- criar uma interface visual.

## Tecnologias

- Python;
- JSON;
- Git e GitHub.

## Situação

Primeira versão funcional entregue e aprovada. O projeto está em desenvolvimento
para a entrega final do Projeto Integrador.
