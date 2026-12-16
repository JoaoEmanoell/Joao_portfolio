# 🚀 João Dev | Portfólio Full Stack

[![CI](https://github.com/JoaoEmanoell/Joao_portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/JoaoEmanoell/Joao_portfolio/actions/workflows/ci.yml)

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Enabled-4169E1)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Cloudinary](https://img.shields.io/badge/Cloudinary-Enabled-3448C5)
![Brevo](https://img.shields.io/badge/Brevo-Email-green)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-28%20Passed-brightgreen)
![Flake8](https://img.shields.io/badge/Flake8-Passed-brightgreen)

## 🌐 Acesse o portfólio

🔗 [João Dev — Portfólio Online](https://joao-portfolio.onrender.com/)

O projeto está publicado no Render, com PostgreSQL
no Neon, armazenamento Cloudinary e integração Brevo.

A hospedagem gratuita pode apresentar uma demora
no primeiro acesso após períodos de inatividade.

---

## 📌 Sobre o projeto

Portfólio profissional desenvolvido com Python e Django, com foco na apresentação de projetos, competências técnicas, certificações e experiências profissionais.

O sistema possui uma interface moderna, responsiva, bilíngue e integrada a um painel administrativo para gerenciamento dinâmico de conteúdo.

A arquitetura contempla integração com serviços em nuvem, armazenamento remoto de mídias, banco de dados PostgreSQL, envio de e-mails transacionais, testes automatizados e integração contínua.

---

## ⚙️ Funcionalidades

- Apresentação profissional.
- Interface responsiva para desktop e mobile.
- Tradução entre português e inglês.
- Animação interativa de habilidades técnicas.
- Catálogo de projetos com imagens e demonstrações.
- Gerenciamento de certificações.
- Visualização de certificados em PDF.
- Download de currículo.
- Formulário de contato.
- Envio automático de notificações por e-mail.
- Armazenamento de mensagens no banco de dados.
- Painel administrativo Django.
- Upload de imagens e documentos.
- Armazenamento remoto de mídias.
- Suporte a SQLite e PostgreSQL.
- Persistência de dados locais com volumes Docker.

---

## 🛠️ Tecnologias utilizadas

### Back-end

- Python 3.12
- Django 5.2
- SQLite
- PostgreSQL
- Psycopg
- DJ Database URL
- Gunicorn
- WhiteNoise
- Pillow
- Python Dotenv
- Requests

### Front-end

- HTML5
- CSS3
- JavaScript
- Design responsivo

### Cloud e integrações

- Neon — banco de dados PostgreSQL.
- Cloudinary — armazenamento de imagens e documentos.
- Brevo — envio de e-mails transacionais.
- Render — plataforma prevista para hospedagem.

### DevOps e qualidade

- Docker
- Docker Compose
- Git
- GitHub Actions
- Flake8
- Autopep8
- Coverage.py
- Django TestCase
- Unittest Mock

---

## 🏗️ Arquitetura

O projeto utiliza uma arquitetura modular, separando responsabilidades de apresentação, regras de aplicação, persistência e integrações externas.

    Navegador
        |
        v
    Django + Gunicorn
        |
        |-- PostgreSQL / Neon
        |-- Cloudinary
        |-- Brevo API
        |-- WhiteNoise
        |
        v
    Templates + HTML + CSS + JavaScript

### Ambientes

| Recurso | Desenvolvimento local | Produção |
|---|---|---|
| Banco de dados | SQLite | PostgreSQL / Neon |
| Mídias | Sistema de arquivos | Cloudinary |
| Arquivos estáticos | Django / WhiteNoise | WhiteNoise |
| Servidor | Django Runserver | Gunicorn |
| E-mails | Opcional | Brevo API |
| Infraestrutura | Docker ou ambiente virtual | Render (planejado) |

O ambiente de testes utiliza SQLite em memória, armazenamento temporário e mocks para serviços externos.

---

## 📂 Estrutura do projeto

    joao_portfolio/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── app/
    │   ├── settings.py
    │   ├── settings_test.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    ├── core/
    │   ├── management/
    │   ├── migrations/
    │   ├── admin.py
    │   ├── forms.py
    │   ├── models.py
    │   ├── services.py
    │   ├── storage.py
    │   ├── test_storage.py
    │   ├── tests.py
    │   └── views.py
    ├── static/
    ├── templates/
    ├── .coveragerc
    ├── .dockerignore
    ├── .env.example
    ├── .flake8
    ├── .gitignore
    ├── compose.yaml
    ├── Dockerfile
    ├── manage.py
    ├── requirements.txt
    ├── requirements-dev.txt
    └── README.md

---

## 🚀 Executando localmente

### 1. Clonar o repositório

    git clone https://github.com/JoaoEmanoell/Joao_portfolio.git
    cd Joao_portfolio

### 2. Criar o ambiente virtual

    python -m venv .venv

### 3. Ativar o ambiente virtual no Windows

    .\.venv\Scripts\Activate.ps1

### 4. Instalar as dependências

    python -m pip install -r requirements-dev.txt

### 5. Configurar as variáveis de ambiente

    Copy-Item .env.example .env

Gere uma chave secreta:

    python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Preencha o arquivo `.env` com a chave gerada.

Para desenvolvimento exclusivamente local, mantenha `DATABASE_URL` vazio e `USE_CLOUDINARY=0`.

### 6. Executar as migrações

    python manage.py migrate

### 7. Popular os dados iniciais (opcional)

    python manage.py seed_portfolio

### 8. Criar um superusuário

    python manage.py createsuperuser

### 9. Iniciar o servidor

    python manage.py runserver 8002

- Portfólio: http://localhost:8002/
- Administração: http://localhost:8002/admin/

---

## 🐳 Executando com Docker

Configure o arquivo `.env` antes de iniciar.

Para execução exclusivamente local, mantenha o PostgreSQL remoto e o Cloudinary desativados.

### Construir e iniciar

    docker compose up --build -d

### Criar um superusuário

    docker compose exec portfolio python manage.py createsuperuser

### Popular os dados iniciais (opcional)

    docker compose exec portfolio python manage.py seed_portfolio

### Verificar os containers

    docker compose ps

### Visualizar os logs

    docker compose logs -f

### Encerrar o sistema

    docker compose down

- Portfólio: http://localhost:8003/
- Administração: http://localhost:8003/admin/

Quando configurados para armazenamento local, o SQLite e as mídias são armazenados em um volume persistente.

**Atenção:** não utilize `docker compose down -v` caso deseje preservar os dados locais.

---

## 🔐 Variáveis de ambiente

| Variável | Finalidade |
|---|---|
| DJANGO_DEBUG | Modo de desenvolvimento |
| DJANGO_SECRET_KEY | Chave secreta do Django |
| DJANGO_ALLOWED_HOSTS | Hosts autorizados |
| DJANGO_CSRF_TRUSTED_ORIGINS | Origens confiáveis |
| DATABASE_URL | Conexão PostgreSQL |
| DB_PATH | Caminho alternativo do SQLite |
| MEDIA_ROOT | Diretório de mídias locais |
| USE_CLOUDINARY | Ativação do armazenamento remoto |
| CLOUDINARY_CLOUD_NAME | Identificação do ambiente Cloudinary |
| CLOUDINARY_API_KEY | Chave de API Cloudinary |
| CLOUDINARY_API_SECRET | Segredo de autenticação Cloudinary |
| BREVO_API_KEY | Chave de API Brevo |
| BREVO_SENDER_NAME | Nome do remetente |
| BREVO_SENDER_EMAIL | E-mail do remetente |
| CONTACT_RECIPIENT_EMAIL | Destinatário das mensagens |

As credenciais reais devem permanecer exclusivamente nas variáveis de ambiente e nunca devem ser publicadas no repositório.

---

## ☁️ Integrações externas

### Neon — PostgreSQL

O sistema permite alternar entre SQLite e PostgreSQL por meio de variáveis de ambiente.

O PostgreSQL é utilizado para persistência remota dos dados do portfólio, incluindo perfil, projetos, habilidades, certificações e mensagens de contato.

### Cloudinary — Armazenamento

O projeto possui um backend de armazenamento personalizado, responsável por direcionar os arquivos conforme seu tipo:

- Imagens: MediaCloudinaryStorage.
- Certificados PDF: RawMediaCloudinaryStorage.

A integração permite manter as mídias disponíveis independentemente do sistema de arquivos do servidor de hospedagem.

### Brevo — E-mails transacionais

O formulário de contato utiliza a API REST do Brevo para enviar notificações por e-mail.

Fluxo de funcionamento:

1. Validação dos dados recebidos.
2. Verificação das regras contra spam.
3. Armazenamento da mensagem no banco de dados.
4. Envio da notificação pela API do Brevo.
5. Confirma
