import bcrypt
from Model.operacoesbd import criarConexao, encerrarConexao, listarBancoDados
import getpass

def autenticacao(conexao, tentativas):
    print(f"\n{'SISTEMA DE OUVIDORIA':=^30}")
    print("Faça login para continuar.\n")

    while tentativas > 0:
        matricula = input("Matrícula: ").strip()
        senha = input("Senha: ")

        usuario = fazer_login(conexao, matricula, senha)
        if usuario:
            return usuario
        else:
            tentativas -= 1
            print(f"Credenciais inválidas. Tentativas restantes: {tentativas}")

    print("\nAcesso bloqueado.\n")
    return False

def fazer_login(conexao, matricula, senha_digitada):
    """
    Verifica as credenciais do usuário.
    Abre uma conexão temporária apenas para autenticação,
    antes da conexão principal da sessão ser criada.
    Retorna True se as credenciais forem válidas, False caso contrário.
    """

    if not conexao:
        print("Erro ao conectar para autenticação.")
        return None

    sql = "SELECT id, senha FROM login WHERE matricula = %s"
    resultado = listarBancoDados(conexao, sql, (matricula,))

    if not resultado:
        return None

    user_id, senha_hash = resultado[0]

    if isinstance(senha_hash, str):
        senha_hash = senha_hash.encode('utf-8')

    if bcrypt.checkpw(senha_digitada.encode('utf-8'), senha_hash):
        return user_id
    else:
        return None