import bcrypt
import mysql.connector

# Defina aqui os dados do usuário
MATRICULA = "123456"
SENHA     = "1"

# Gera o hash da senha
senha_hash = bcrypt.hashpw(SENHA.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

# Salva no banco
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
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