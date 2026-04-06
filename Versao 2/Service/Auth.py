import bcrypt
from Model.operacoesbd import *
def fazer_login( matricula, senha_digitada):
    sql = "SELECT senha FROM login WHERE matricula = %s"

    #-------- Acesso ao banco de dados --------
    conexao = criarConexao("localhost", "root", "root", "ouvidoria_unifacisa")

    resultado = listarBancoDados(conexao, sql, (matricula,))

    encerrarConexao(conexao)
    #----------------------------------------

    if not resultado:
        return False  # matricula não encontrada

    senha_hash = resultado[0][0]

    if isinstance(senha_hash, str):
        senha_hash = senha_hash.encode('utf-8')

    if bcrypt.checkpw(senha_digitada.encode('utf-8'), senha_hash):
        return True # Matricula e senha OK
    else:
        return False # Matricula OK senha incorreta