# Modulo de Clinicas - Projeto Integrador (Django)

Aplicacao web desenvolvida em **Django** (arquitetura MVT) integrada ao **PostgreSQL** via **Django ORM**, implementando o modulo **Clinicas** (/clinicas/) para o Projeto Integrador.

## Funcionalidades

- **Cadastro de clinicas:** criacao de registros com id (UUID), 
ome, cnpj, endereco, 	elefone, email, horario_funcionamento, status (Ativa / Inativa) e datas automaticas de criacao e atualizacao.
- **Listagem e busca:** exibicao das clinicas cadastradas e filtragem por nome de clinica ativa.
- **Gestao de status e exclusao:** alternancia rapida entre Ativa e Inativa e remocao de registros.
- **Django Admin:** gerenciamento administrativo em /admin/.

## Tecnologias utilizadas

- **Python** & **Django** (ORM e MVT)
- **PostgreSQL** (hospedado na Neon, com sslmode=require)
- **HTML / Templates Django**

## Estrutura do projeto

- clinicas/: aplicativo responsavel pelo model Clinica, ClinicaQuerySet, views, rotas (urls.py), admin e template (	emplates/clinicas/lista.html).
- setup/: configuracoes globais do projeto (settings.py e urls.py).
- manage.py: utilitario de linha de comando do Django.

## Como executar localmente

1. Ative o ambiente virtual: .\venv\Scripts\activate
2. Configure a conexao com o PostgreSQL no arquivo setup/settings.py
3. Rode as migracoes: python manage.py migrate
4. Crie um superusuario (opcional): python manage.py createsuperuser
5. Inicie o servidor: python manage.py runserver
6. Acesse [http://127.0.0.1:8000/clinicas/](http://127.0.0.1:8000/clinicas/) (ou /admin/)