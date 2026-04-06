import flet as ft
from View.login import LoginView
from View.dashboard import DashboardView


def main(page: ft.Page):
    page.title = "Ouvidoria Unifacisa"
    page.bgcolor = "#2346b7"
    page.window.width = 1100
    page.window.height = 700
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def carregar_rota(rota):
        page.controls.clear()

        if page.route == "/" or page.route == "":
            page.bgcolor = "#2346b7"
            page.vertical_alignment = ft.MainAxisAlignment.CENTER
            page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
            page.controls.append(LoginView(page))

        elif page.route == "/dashboard":
            page.bgcolor = "#eef1f7"
            page.vertical_alignment = ft.MainAxisAlignment.START
            page.horizontal_alignment = ft.CrossAxisAlignment.START
            page.controls.append(DashboardView(page))

        page.update()

    page.on_route_change = carregar_rota

    # Carrega a tela de login diretamente na primeira vez
    page.controls.append(LoginView(page))
    page.update()


ft.run(main)