# 🚀 João Dev | Portfólio Full Stack

[![CI](https://github.com/JoaoEmanoell/Joao_portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/JoaoEmanoell/Joao_portfolio/actions/workflows/ci.yml)

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-14%20Passed-brightgreen)
![Flake8](https://img.shields.io/badge/Flake8-Passed-brightgreen)

## 📌 Sobre o projeto

Portfólio profissional desenvolvido com Python e Django,
com foco na apresentação de projetos, competências
técnicas, certificações e experiências profissionais.

O sistema possui uma interface moderna, responsiva,
bilíngue e integrada a um painel administrativo para
gerenciamento dinâmico de conteúdo.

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
- Armazenamento de mensagens no banco de dados.
- Painel administrativo Django.
- Upload de imagens e documentos.
- Persistência de dados com volumes Docker.

---

## 🛠️ Tecnologias utilizadas

### Back-end

- Python
- Django
- SQLite
- Gunicorn
- WhiteNoise
- Pillow
- Python Dotenv

### Front-end

- HTML5
- CSS3
- JavaScript
- Design responsivo

### DevOps e qualidade

- Docker
- Docker Compose
- Git
- GitHub Actions
- Flake8
- Coverage.py
- Django TestCase

---

## 📂 Estrutura do projeto

    joao_portfolio/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── app/
    ├── core/
    │   ├── management/
    │   ├── migrations/
    │   ├── admin.py
    │   ├── forms.py
    │   ├── models.py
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

    git clone URL_DO_REPOSITORIO
    cd joao_portfolio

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

Preencha o arquivo .env com a chave gerada.

### 6. Executar as migrações

    python manage.py migrate

### 7. Popular os dados iniciais (opcional)

    python manage.py seed_portfolio

### 8. Criar um superusuário

    python manage.py createsuperuser

### 9. Iniciar o servidor

    python manage.py runserver 8002

Portfólio: http://localhost:8002/

Administração: http://localhost:8002/admin/

---

## 🐳 Executando com Docker

Configure o arquivo .env antes de iniciar.

### Construir a imagem

    docker compose build

### Iniciar o container

    docker compose up -d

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

Portfólio: http://localhost:8003/

Administração: http://localhost:8003/admin/

O banco de dados e as mídias são armazenados em um
volume persistente.

**Atenção:** não utilize docker compose down -v caso
deseje preservar os dados.

---

## 🧪 Testes automatizados

O projeto possui 14 testes automatizados, abrangendo:

- Models.
- Views.
- Formulários.
- Painel administrativo.
- Validação de dados.
- Proteção CSRF.
- Honeypot.
- Limitação de envio por sessão.
- Visibilidade de conteúdo.
- Comando de população inicial.

### Executar os testes

    python manage.py test

### Verificar a qualidade do código

    python -m flake8

### Executar testes com cobertura

    python -m coverage run manage.py test
    python -m coverage report -m

### Gerar relatório HTML

    python -m coverage html

### Resultados atuais

| Indicador | Resultado |
|---|---|
| Testes automatizados | 14/14 |
| Cobertura de instruções do core | 100% |
| Instruções cobertas | 101/101 |
| Violações Flake8 | 0 |

A cobertura considera a aplicação core, excluindo
migrações e arquivos de testes.

---

## 🔄 Integração contínua (CI)

O projeto possui um workflow GitHub Actions configurado
para executar automaticamente:

- Instalação de dependências.
- Verificação do Django.
- Verificação de migrações.
- Análise de código com Flake8.
- Coleta de arquivos estáticos.
- Testes automatizados.
- Validação de cobertura mínima de 95%.

---

## 🔒 Segurança

- Variáveis de ambiente.
- Chave secreta fora do código-fonte.
- Proteção CSRF.
- Validação de formulários.
- Honeypot contra spam.
- Limitação de envio por sessão.
- Configuração de cookies seguros em produção.
- Container executado com usuário não root.
- Banco de dados e mídias fora do versionamento.

Para produção, é necessário configurar HTTPS,
armazenamento persistente, entrega segura de mídias,
limitação de requisições por IP e DEBUG desativado.

---

## 📊 Projetos apresentados

| Projeto | Descrição |
|---|---|
| SGE | Sistema de Gestão de Estoque |
| Escala Pro | Sistema de gerenciamento de escalas |
| AutoMotors | Sistema de gestão de veículos |

---

## 👨‍💻 Desenvolvedor

**João Emanoel Lopes**

Desenvolvedor Back-end Python | Django | REST APIs |
SQL | Docker

- GitHub: https://github.com/JoaoEmanoell
- LinkedIn: https://www.linkedin.com/in/jo%C3%A3o-emanoel-lopes-1685241a2/

---

Desenvolvido com Python e Django.
