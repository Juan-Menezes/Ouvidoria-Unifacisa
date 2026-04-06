import flet as ft
from Service.Auth import *


def LoginView(page: ft.Page):
    page.title = "Ouvidoria Unifacisa"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Centralização da página
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = "#2346b7"

    # COMPONENTES
    logo = ft.Image(
    src="https://instructure-uploads.s3.amazonaws.com/account_120930000000000001/attachments/164/4447_Logo_04082017100740.jpg",
    width=250,
    height=80
    )

    titulo = ft.Text(
        "Ouvidoria Unifacisa",
        size=28,
        weight="bold"
    )

    subtitulo = ft.Text(
        "Acesse sua conta",
        size=16,
        color="grey"
    )

    login = ft.TextField(
        label="Login",
        width=300
    )

    senha = ft.TextField(
        label="Senha",
        password=True,
        width=300
    )

    mensagem = ft.Text()

    def logar(e):
        if not login.value:
            login.error_text = "Campo obrigatório"
        else:
            login.error_text = None

        if not senha.value:
            senha.error_text = "Campo obrigatório"
        else:
            senha.error_text = None

        page.update()

        if not login.value or not senha.value:
            return

        # 🔐 CHAMANDO O SERVICE REAL
        if fazer_login(login.value, senha.value):
            mensagem.value = "Logado com sucesso!"
            mensagem.color = "green"
            page.update()
            page.route = "/dashboard"
            page.on_route_change(None)
            return
        else:
            mensagem.value = "Usuário ou senha inválidos"
            mensagem.color = "red"

        page.update()

    botao_login = ft.ElevatedButton(
        "Entrar",
        width=300,
        on_click=logar
    )

    # CARD (container estilizado)
    return ft.Container(
        content=ft.Column(
            [
                logo,
                titulo,
                subtitulo,
                ft.Divider(height=20, color="transparent"),
                login,
                senha,
                botao_login,
                mensagem
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
        ),
        padding=30,
        border_radius=10,
        bgcolor="#f5f5f5",
        width=350,
        shadow=ft.BoxShadow(
            blur_radius=10,
            color="black12"
        )
    )

    