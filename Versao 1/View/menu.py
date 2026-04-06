import os
from Model.Reclamacao import (
    listar_manifestacoes,
    buscar_por_id,
    registrar_manifestacao,
    atualizar_manifestacao,
    remover_manifestacao,
    contar_manifestacoes
)

# Helpers de leitura

def lerInteiro(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número válido!")


def lerTexto(msg):
    while True:
        texto = input(msg).strip()
        if texto:
            return texto
        print("Campo não pode estar vazio.")


def escolherTipo():
    tipos = {"1": "Reclamação", "2": "Sugestão", "3": "Elogio"}
    while True:
        print("\nTipo da manifestação:")
        print("  1 - Reclamação")
        print("  2 - Sugestão")
        print("  3 - Elogio")
        opcao = input("Escolha (1/2/3): ").strip()
        if opcao in tipos:
            return tipos[opcao]
        print("Opção inválida.")


def pausar():
    input("\nPressione ENTER para continuar...")
    os.system('cls' if os.name == 'nt' else 'clear')


#Menu

def exibir_menu():
    print(f"""
{'SISTEMA DE OUVIDORIA':=^35}
  1 - Listar Manifestações
  2 - Adicionar Manifestação
  3 - Pesquisar Manifestação por ID
  4 - Atualizar Manifestação
  5 - Remover Manifestação
  6 - Quantidade total de Manifestações
  7 - Sair""")
    return lerInteiro("\nDigite uma opção: ")


#Ações

def acao_listar(conexao, login_id):
    manifestacoes = listar_manifestacoes(conexao, login_id)
    if manifestacoes:
        print("""
---------------------------------------------------------------
ID  | TIPO         | TITULO               | DATA
---------------------------------------------------------------""")
        for m in manifestacoes:
            # m = (id, titulo, descricao, status, data_criacao)
            print(f"{m[0]:<3} | {m[3]:<12} | {m[1]:<20} | {m[4]}")
    else:
        print("Nenhuma manifestação encontrada.")
    pausar()


def acao_adicionar(conexao,login_id):
    titulo = lerTexto("Título: ")
    descricao = lerTexto("Descrição: ")
    tipo = escolherTipo()

    novo_id = registrar_manifestacao(conexao, titulo, descricao, tipo, login_id)
    if novo_id:
        print(f"\nManifestação adicionada com sucesso! ID: {novo_id}")
    else:
        print("\nErro ao adicionar manifestação.")
    pausar()


def acao_pesquisar(conexao, login_id):
    codigo = lerInteiro("ID da manifestação: ")
    m = buscar_por_id(conexao, codigo,login_id)

    if m:
        print(f"""
ID:        {m[0]}
Título:    {m[1]}
Descrição: {m[2]}
Tipo:      {m[3]}
Data:      {m[4]}""")
    else:
        print("Nenhuma manifestação encontrada para o ID informado.")
    pausar()


def acao_atualizar(conexao, login_id):
    codigo = lerInteiro("ID da manifestação a atualizar: ")

    # Verifica se existe antes de pedir os novos dados
    if not buscar_por_id(conexao, codigo, login_id):
        print("Nenhuma manifestação encontrada para o ID informado.")
        pausar()
        return

    titulo = lerTexto("Novo título: ")
    descricao = lerTexto("Nova descrição: ")
    tipo = escolherTipo()

    linhas = atualizar_manifestacao(conexao, codigo, titulo, descricao, tipo, login_id)
    print("Manifestação atualizada com sucesso!" if linhas else "Erro ao atualizar.")
    pausar()


def acao_remover(conexao, login_id):
    codigo = lerInteiro("ID da manifestação a remover: ")
    linhas = remover_manifestacao(conexao, codigo, login_id)
    if linhas:
        print("Manifestação removida com sucesso!")
    else:
        print("Nenhuma manifestação encontrada para o ID informado.")
    pausar()


def acao_contar(conexao, login_id):
    total = contar_manifestacoes(conexao, login_id)
    print(f"\nTotal de manifestações cadastradas: {total}")
    pausar()


def acao_sair(conexao, login_id):
    print("\nObrigado por usar o Sistema de Ouvidoria!")
    input("Pressione ENTER para sair...")


#Dispatcher

_acoes = {
    1: acao_listar,
    2: acao_adicionar,
    3: acao_pesquisar,
    4: acao_atualizar,
    5: acao_remover,
    6: acao_contar,
    7: acao_sair,
}


def processar_opcao(opcao, conexao, login_id):
    acao = _acoes.get(opcao)
    if acao:
        acao(conexao, login_id)
    else:
        print("Opção inválida!")
        pausar()