from Model.operacoesbd import criarConexao, encerrarConexao, insertNoBancoDados, listarBancoDados, atualizarBancoDados, excluirBancoDados

# Configurações do banco de dados
DB_HOST = "localhost"
DB_USER = "root"
DB_PASS = "root"
DB_NAME = "ouvidoria_unifacisa"


def _get_conexao():
    return criarConexao(DB_HOST, DB_USER, DB_PASS, DB_NAME)


def listar_reclamacoes():
    """Retorna todas as reclamações cadastradas."""
    conexao = _get_conexao()
    if not conexao:
        return []
    sql = "SELECT id, titulo, descricao, status, data_criacao FROM reclamacoes ORDER BY data_criacao DESC"
    resultados = listarBancoDados(conexao, sql)
    encerrarConexao(conexao)
    return resultados


def buscar_por_codigo(codigo):
    """Busca uma reclamação pelo código (id)."""
    conexao = _get_conexao()
    if not conexao:
        return None
    sql = "SELECT id, titulo, descricao, status, data_criacao FROM reclamacoes WHERE id = %s"
    resultados = listarBancoDados(conexao, sql, (codigo,))
    encerrarConexao(conexao)
    if resultados:
        return resultados[0]
    return None


def registrar_reclamacao(titulo, descricao):
    """Registra uma nova reclamação com status 'Pendente'."""
    conexao = _get_conexao()
    if not conexao:
        return None
    sql = "INSERT INTO reclamacoes (titulo, descricao, status) VALUES (%s, %s, %s)"
    novo_id = insertNoBancoDados(conexao, sql, (titulo, descricao, "Pendente"))
    encerrarConexao(conexao)
    return novo_id


def atualizar_reclamacao(codigo, titulo, descricao, status):
    """Atualiza uma reclamação existente pelo código."""
    conexao = _get_conexao()
    if not conexao:
        return 0
    sql = "UPDATE reclamacoes SET titulo = %s, descricao = %s, status = %s WHERE id = %s"
    linhas = atualizarBancoDados(conexao, sql, (titulo, descricao, status, codigo))
    encerrarConexao(conexao)
    return linhas


def remover_reclamacao(codigo):
    """Remove uma reclamação pelo código."""
    conexao = _get_conexao()
    if not conexao:
        return 0
    sql = "DELETE FROM reclamacoes WHERE id = %s"
    linhas = excluirBancoDados(conexao, sql, (codigo,))
    encerrarConexao(conexao)
    return linhas


def contar_reclamacoes():
    """Retorna a quantidade total de reclamações cadastradas."""
    conexao = _get_conexao()
    if not conexao:
        return 0
    sql = "SELECT COUNT(*) FROM reclamacoes"
    resultados = listarBancoDados(conexao, sql)
    encerrarConexao(conexao)
    if resultados:
        return resultados[0][0]
    return 0
