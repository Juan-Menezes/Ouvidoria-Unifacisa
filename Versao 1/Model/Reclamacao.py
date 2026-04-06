from Model.operacoesbd import (
    insertNoBancoDados,
    listarBancoDados,
    atualizarBancoDados,
    excluirBancoDados
)

# A conexão é sempre recebida como parâmetro — gerenciada pelo main.py


def listar_manifestacoes(conexao, login_id):
    """Retorna todas as reclamações cadastradas."""
    sql = "SELECT id, titulo, descricao, tipo, data_criacao FROM reclamacoes WHERE login_id = %s ORDER BY data_criacao DESC"
    return listarBancoDados(conexao, sql, (login_id,))


def buscar_por_id(conexao, codigo, login_id):
    """Busca uma reclamação pelo código (id)."""
    sql = "SELECT id, titulo, descricao, tipo, data_criacao FROM reclamacoes WHERE id = %s AND login_id = %s"
    resultados = listarBancoDados(conexao, sql, (codigo,  login_id))
    return resultados[0] if resultados else None


def registrar_manifestacao(conexao, titulo, descricao, tipo, login_id):
    """Registra uma nova reclamação com status 'Pendente'."""
    sql = "INSERT INTO reclamacoes (titulo, descricao, tipo, login_id) VALUES (%s, %s, %s, %s)"
    return insertNoBancoDados(conexao, sql, (titulo, descricao, tipo, login_id))


def atualizar_manifestacao(conexao, codigo, titulo, descricao, tipo, login_id):
    """Atualiza uma reclamação existente pelo código."""
    sql = "UPDATE reclamacoes SET titulo = %s, descricao = %s, tipo = %s WHERE id = %s AND login_id = %s"
    return atualizarBancoDados(conexao, sql, (titulo, descricao, tipo, codigo, login_id))


def remover_manifestacao(conexao, codigo, login_id):
    """Remove uma reclamação pelo código."""
    sql = "DELETE FROM reclamacoes WHERE id = %s AND login_id = %s"
    return excluirBancoDados(conexao, sql, (codigo,login_id))


def contar_manifestacoes(conexao, login_id):
    """Retorna a quantidade total de reclamações cadastradas."""
    sql = "SELECT COUNT(*) FROM reclamacoes WHERE login_id = %s"
    resultado = listarBancoDados(conexao, sql, (login_id, ))
    return resultado[0][0] if resultado else 0