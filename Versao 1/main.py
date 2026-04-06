import os
from dotenv import load_dotenv
from Model.operacoesbd import criarConexao, encerrarConexao
from View.menu import exibir_menu, processar_opcao
from Service.Auth import autenticacao

load_dotenv()

def main():
    conexao = criarConexao(
        os.getenv("DB_HOST"),
        os.getenv("DB_USER"),
        os.getenv("DB_PASS"),
        os.getenv("DB_NAME")
    )

    if not conexao:
        print("Ocorreu um erro interno no App: BD_CONNECTION.")
        return

    try:
        autenticado = autenticacao(conexao, 3)

        if not autenticado:
            print("Encerrando sistema...")
            return

        opcao = None
        while opcao != 7:
            opcao = exibir_menu()
            os.system('cls' if os.name == 'nt' else 'clear')
            processar_opcao(opcao, conexao,autenticado)

    finally:
        encerrarConexao(conexao)


if __name__ == "__main__":
    main()