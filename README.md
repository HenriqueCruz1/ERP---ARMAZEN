# ERP ARMAZEN

**Sistema de gerenciamento de estoque desenvolvido com Python, Flask e PostgreSQL.**

O ERP ARMAZEN é um projeto de desenvolvimento de software criado com o objetivo de aplicar conceitos de programação, orientação a objetos, desenvolvimento web e integração com bancos de dados relacionais.

A aplicação permite o gerenciamento de produtos e o controle de estoque por usuário, oferecendo uma interface web e uma versão executada diretamente pelo terminal.

## Tecnologias utilizadas

- **Python:** linguagem principal do backend.
- **Flask:** framework utilizado no desenvolvimento da aplicação web.
- **PostgreSQL:** banco de dados relacional.
- **Psycopg 3:** integração entre Python e PostgreSQL.
- **HTML5 e CSS3:** estrutura e estilização das interfaces.
- **JavaScript:** interações e comunicação com o backend.
- **Git e GitHub:** versionamento e gerenciamento do código.

## Funcionalidades

### Autenticação de usuários

- Login de usuários.
- Validação de credenciais.
- Armazenamento de senhas utilizando hash PBKDF2-HMAC-SHA256 com salt.
- Gerenciamento de sessões.

### Gerenciamento de produtos

- Cadastro de produtos.
- Listagem de produtos.
- Busca de produtos.
- Atualização de informações.
- Exclusão de produtos.
- Controle de preços e quantidades.

### Controle de acesso

- Associação dos produtos aos respectivos usuários.
- Separação dos dados de estoque por usuário.
- Verificação de propriedade dos registros nas operações de gerenciamento.

## Organização do projeto

O projeto utiliza programação orientada a objetos e separação de responsabilidades para organizar as operações relacionadas à autenticação e ao gerenciamento de produtos.

O fluxo geral da aplicação web pode ser representado da seguinte maneira:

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
       Serviços Python
             |
             v
         PostgreSQL
```

Essa organização busca facilitar a manutenção, reutilização de código e evolução da aplicação.

## Estrutura do projeto

```text
ERP-ARMAZEN/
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
│   └── js/
│       ├── login.js
│       └── produtos.js
│
├── app.py
├── main.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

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

Os produtos possuem relacionamento com os usuários, permitindo que cada usuário gerencie seu próprio estoque.

### Preparação do banco de dados

Antes de executar a aplicação, é necessário criar o banco de dados localmente no PostgreSQL.

Execute:

```sql
CREATE DATABASE erp;
```

**Criação das tabelas:**

- A tabela `usuarios` possui um método de criação automática (`criar_tabela()`), que utiliza `CREATE TABLE IF NOT EXISTS`.
- A tabela `produtos` deve ser criada manualmente no PostgreSQL antes da execução do sistema.

A estrutura da tabela `produtos` deve respeitar os campos e relacionamentos esperados pelo código da aplicação.

## Como executar

### Pré-requisitos

- Python 3 instalado.
- PostgreSQL instalado e configurado.
- Git.

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd ERP-ARMAZEN
```

### 2. Criar e ativar o ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Configure as credenciais e a chave de sessão no terminal:

```bash
export DB_PASSWORD="sua_senha_do_postgresql"
export SECRET_KEY="sua_chave_secreta"
```

Para gerar uma chave secreta aleatória, utilize:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

As variáveis devem ser configuradas no ambiente antes de iniciar a aplicação.

### 5. Executar a aplicação web

```bash
python app.py
```

Acesse o endereço local disponibilizado pelo Flask no terminal.

### Execução pelo terminal

O projeto também possui uma interface de gerenciamento executada diretamente pelo terminal:

```bash
python main.py
```

## Objetivos de desenvolvimento

O ERP ARMAZEN também representa um projeto de aprendizado e evolução técnica, permitindo explorar conceitos importantes do desenvolvimento de software:

- Programação orientada a objetos.
- Separação de responsabilidades.
- Desenvolvimento de aplicações web.
- Integração com bancos de dados relacionais.
- Autenticação e segurança.
- Operações CRUD.
- Comunicação entre frontend e backend.

## Próximas melhorias

- Ampliação da cobertura de testes automatizados.
- Evolução da organização dos módulos.
- Aprimoramento da validação de dados.
- Expansão das funcionalidades de gerenciamento de estoque.
- Melhorias no tratamento de erros e na segurança.

---

**ERP ARMAZEN — Projeto de estudo e portfólio em desenvolvimento.**