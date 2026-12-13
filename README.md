# ERP ARMAZEN

**Sistema de gerenciamento de estoque desenvolvido com Python, Flask e PostgreSQL.**

O ERP ARMAZEN é um projeto de desenvolvimento web criado com o objetivo de aplicar conceitos de programação, orientação a objetos, arquitetura de software e integração com banco de dados.

A aplicação permite o gerenciamento de produtos e controle de estoque por usuário, utilizando uma estrutura que separa as responsabilidades entre as camadas da aplicação.

## Tecnologias utilizadas

- **Python:** linguagem principal do backend.
- **Flask:** framework utilizado para construção da aplicação web.
- **PostgreSQL:** banco de dados relacional.
- **Psycopg:** integração entre Python e PostgreSQL.
- **HTML5 e CSS3:** estrutura e estilização das interfaces.
- **JavaScript:** interações e comunicação com o backend.
- **Git e GitHub:** versionamento e gerenciamento do código.

## Funcionalidades

### Autenticação de usuários
- Login de usuários.
- Validação de credenciais.
- Armazenamento seguro de senhas utilizando hash PBKDF2-HMAC-SHA256 com salt.
- Gerenciamento de sessão.

### Gerenciamento de produtos
- Cadastro de produtos.
- Listagem de produtos.
- Busca de produtos.
- Atualização de informações.
- Exclusão de produtos.
- Controle de quantidade e preço.

### Controle de acesso
- Associação dos produtos aos respectivos usuários.
- Isolamento dos dados de estoque por usuário.
- Validação de propriedade dos registros nas operações de consulta e alteração.

## Arquitetura do projeto

O backend utiliza uma organização baseada na separação de responsabilidades, dividindo as operações entre serviços e repositórios.

Fluxo principal:

```text
          Usuário
             |
             v
       Interface Web
             |
             v
        Flask / App
             |
             v
         Services
      (Regras de negócio)
             |
             v
        Repositories
      (Acesso aos dados)
             |
             v
         PostgreSQL
```

Essa organização busca facilitar a manutenção, reutilização de código e evolução da aplicação.

## Estrutura do projeto

```text
ERP-ARMAZEN/
│
├── app.py
├── database.py
│
├── usuarios/
│   ├── functions_usuarios.py
│   └── menu_usuarios.py
│
├── produtos/
│   ├── functions_produtosPOO.py
│   └── menu_produtos.py
│
├── templates/
│   ├── login.html
│   └── produtos.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── produtos.js
│
└── README.md
```

*Estrutura ilustrativa baseada na organização atual do projeto.*

## Banco de dados

O projeto utiliza PostgreSQL para persistência dos dados.

Entre as principais entidades estão:

**Usuários**
- Identificador.
- Login.
- Hash da senha.
- Data de criação.

**Produtos**
- Identificador.
- Nome.
- Preço.
- Quantidade em estoque.
- Identificador do usuário responsável.

Os produtos possuem relacionamento com os usuários, permitindo que cada usuário visualize e gerencie seu próprio estoque.

## Como executar

### Pré-requisitos

- Python instalado.
- PostgreSQL instalado e configurado.
- Git.
- Banco de dados criado para a aplicação.

### Configuração

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Acesse a pasta do projeto:

```bash
cd ERP-ARMAZEN
```

3. Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

4. Instale as dependências necessárias do projeto.

5. Configure a conexão com o PostgreSQL em `database.py`, conforme as configurações do seu ambiente.

6. Execute a aplicação:

```bash
python app.py
```

7. Acesse a aplicação pelo endereço local disponibilizado pelo Flask.

## Objetivos de desenvolvimento

O ERP ARMAZEN também funciona como projeto de aprendizado e evolução técnica, permitindo explorar conceitos importantes do desenvolvimento backend, como:

- Programação orientada a objetos.
- Separação de responsabilidades.
- Arquitetura em camadas.
- Desenvolvimento de aplicações web.
- Integração com banco de dados relacionais.
- Autenticação e segurança.
- Operações CRUD.
- Comunicação entre frontend e backend.

## Próximas melhorias

- Ampliação da cobertura de testes automatizados.
- Evolução da arquitetura e organização dos módulos.
- Aprimoramento da validação de dados.
- Expansão das funcionalidades de gerenciamento de estoque.
- Melhorias na segurança e no tratamento de erros.

---

**ERP ARMAZEN — Projeto de estudo e portfólio em desenvolvimento.**