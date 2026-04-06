Sistema de Ouvidoria (MySQL)

Sobre o Projeto
O Sistema de Ouvidoria é uma aplicação desenvolvida para gerenciar manifestações de usuários, como:
- Reclamações
- Sugestões
- Elogios

Funcionalidades
- Cadastro de manifestações
- Listagem de registros
- Atualização de status
- Exclusão de manifestações
- Integração com Banco de Dados Relacional (SQL)

Tecnologias
- Python
- SQL

Como Executar:

# Sistema de Ouvidoria

Sistema em Python com MySQL para gerenciar manifestações (reclamações, sugestões e elogios) com autenticação por matrícula e senha.

---

## Arquitetura

```
ouvidoria/
│
├── main.py                  # Ponto de entrada: login, conexão única, loop do menu
│
├── Model/
│   ├── __init__.py
│   ├── operacoesbd.py       # Funções de auxilio a operações no Banco de dados
│   └── Reclamacao.py        # Camada de Dados: Lógica de Pesquisa, Inserção e Atualização dos dados
│
├── Service/
│   ├── __init__.py
│   └── Auth.py              # Camada de Serviço: Regras e logica necessária para autenticar os usuarios
│   
│
├── View/
│   ├── __init__.py
│   └── menu.py              # UI + orquestração: lê input, acessa dados via Model, exibe resultado
│
├── .env                     # Credenciais do banco (não versionar)
├── .gitignore
└── README.md
```

### Fluxo de dados

```
main.py
  └─► [conexão única com o banco de dados criada]
    └─► Auth.py (login)
       └─► menu.py (View)
            └─► Reclamacao.py (Model)
                 └─► operacoesbd.py (Model)
                      └─► MySQL
```

---

## Banco de Dados

```sql
CREATE DATABASE ouvidoria;
USE ouvidoria;

CREATE TABLE login (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    matricula VARCHAR(20) NOT NULL UNIQUE,
    senha     VARCHAR(255) NOT NULL  -- hash bcrypt
);

CREATE TABLE reclamacoes (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    titulo       VARCHAR(30)  NOT NULL,
    descricao    VARCHAR(100) NOT NULL,
    tipo         VARCHAR(25)  NOT NULL,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    login_id     INT NOT NULL,
    
    FOREIGN KEY (login_id) REFERENCES login(id)
);

```

### Inserir usuário de login

Crie um arquivo `criar_usuario.py` na raiz do projeto, rode uma única vez e delete depois:

```python
import bcrypt
import mysql.connector

# Defina aqui os dados do usuário
MATRICULA = "12345"
SENHA     = "minha_senha"

# Gera o hash da senha
senha_hash = bcrypt.hashpw(SENHA.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

# Salva no banco
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha_do_mysql",
    database="ouvidoria"
)
cursor = conn.cursor()
cursor.execute(
    "INSERT INTO login (matricula, senha) VALUES (%s, %s)",
    (MATRICULA, senha_hash)
)
conn.commit()
conn.close()

print("Usuário criado com sucesso!")
```

```bash
python criar_usuario.py
```

> A senha nunca é salva em texto puro — o bcrypt gera um hash que o `Auth.py` usa para validar o login.

---

## Configuração

1. Clone o repositório e acesse a pasta:
```bash
git clone <url>
cd ouvidoria
```

2. Instale as dependências:
```bash
pip install mysql-connector-python bcrypt python-dotenv
```

3. Configure o arquivo `.env`:
```
DB_HOST=localhost
DB_USER=root
DB_PASS=sua_senha
DB_NAME=ouvidoria
```

4. Crie as tabelas no MySQL (scripts acima).

5. Execute:
```bash
python main.py
```

---

## Autores

- Juan Carlos Costa de Menezes — 2613080086
- Kauã Brandon Pereira Lucena — 2613080063
- Carlos Arthur Morais Santos — 2613080080
- Paulo Henrique Santos Felipe — 2613080028