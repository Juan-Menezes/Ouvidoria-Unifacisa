import flet as ft
from Service.ReclamacaoService import (
    listar_reclamacoes,
    buscar_por_codigo,
    registrar_reclamacao,
    atualizar_reclamacao,
    remover_reclamacao,
    contar_reclamacoes,
)


def DashboardView(page: ft.Page):
    page.title = "Ouvidoria Unifacisa - Dashboard"
    page.bgcolor = "#eef1f7"
    page.scroll = ft.ScrollMode.AUTO

    # ========================
    # CORES E ESTILOS
    # ========================
    COR_PRIMARIA = "#2346b7"
    COR_PRIMARIA_ESCURA = "#1a3590"
    COR_SUCESSO = "#2e7d32"
    COR_ERRO = "#c62828"
    COR_AVISO = "#f57f17"
    COR_CARD_BG = "#ffffff"
    COR_FUNDO = "#eef1f7"

    # ========================
    # ÁREA DE CONTEÚDO DINÂMICO
    # ========================
    conteudo_area = ft.Column(
        spacing=15,
        expand=True,
    )

    mensagem_snack = ft.SnackBar(content=ft.Text(""))

    def mostrar_mensagem(texto, cor="green"):
        mensagem_snack.content = ft.Text(texto, color="white", weight="bold")
        mensagem_snack.bgcolor = COR_SUCESSO if cor == "green" else COR_ERRO if cor == "red" else COR_AVISO
        mensagem_snack.open = True
        page.update()

    # ========================
    # FUNCIONALIDADES
    # ========================

    def _status_chip(status_text):
        """Retorna um chip colorido para o status."""
        cor = COR_SUCESSO if status_text == "Resolvida" else COR_AVISO if status_text == "Em Andamento" else COR_PRIMARIA
        return ft.Container(
            content=ft.Text(status_text, size=11, color="white", weight="bold"),
            bgcolor=cor,
            border_radius=12,
            padding=ft.padding.symmetric(horizontal=10, vertical=4),
        )

    def _card_wrapper(titulo_card, conteudo_widget):
        """Envolve conteúdo em um card estilizado."""
        return ft.Container(
            content=ft.Column([
                ft.Text(titulo_card, size=20, weight="bold", color=COR_PRIMARIA),
                ft.Divider(height=1, color="#ddd"),
                conteudo_widget,
            ], spacing=12),
            bgcolor=COR_CARD_BG,
            border_radius=12,
            padding=25,
            shadow=ft.BoxShadow(blur_radius=8, color="#0000001a", offset=ft.Offset(0, 2)),
            margin =ft.margin.only(left=20),
        )

    # ---------- 1. LISTAR RECLAMAÇÕES ----------
    def listar_view(e=None):
        conteudo_area.controls.clear()
        reclamacoes = listar_reclamacoes()

        if not reclamacoes:
            conteudo_area.controls.append(
                _card_wrapper("📋 Reclamações Registradas", ft.Text("Nenhuma reclamação encontrada.", size=14, color="grey"))
            )
        else:
            linhas = []
            for r in reclamacoes:
                id_rec, titulo_rec, descricao_rec, status_rec, data_rec = r
                data_formatada = str(data_rec)[:16] if data_rec else "—"
                linhas.append(
                    ft.Container(
                        content=ft.Row([
                            ft.Container(
                                content=ft.Text(f"#{id_rec}", size=13, weight="bold", color=COR_PRIMARIA),
                                width=50,
                            ),
                            ft.Container(
                                content=ft.Column([
                                    ft.Text(titulo_rec, size=14, weight="bold"),
                                    ft.Text(descricao_rec[:80] + ("..." if len(str(descricao_rec)) > 80 else ""), size=12, color="grey"),
                                ], spacing=2),
                                expand=True,
                            ),
                            _status_chip(status_rec if status_rec else "Pendente"),
                            ft.Text(data_formatada, size=11, color="grey"),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        padding=ft.padding.symmetric(vertical=10, horizontal=5),
                        border=ft.border.only(bottom=ft.BorderSide(1, "#eee")),
                    )
                )

            conteudo_area.controls.append(
                _card_wrapper(
                    f"📋 Reclamações Registradas ({len(reclamacoes)})",
                    ft.Column(linhas, spacing=0, scroll=ft.ScrollMode.AUTO, height=400),
                )
            )
        page.update()

    # ---------- 2. REGISTRAR NOVA RECLAMAÇÃO ----------
    def registrar_view(e=None):
        conteudo_area.controls.clear()

        campo_titulo = ft.TextField(
            label="Título da Reclamação",
            width=650,
            border_radius=8,
            border_color=COR_PRIMARIA,
            focused_border_color=COR_PRIMARIA,
        )
        campo_descricao = ft.TextField(
            label="Descrição detalhada",
            width=650,
            multiline=True,
            min_lines=4,
            max_lines=8,
            border_radius=8,
            border_color=COR_PRIMARIA,
            focused_border_color=COR_PRIMARIA,
        )

        def salvar(ev):
            if not campo_titulo.value:
                campo_titulo.error_text = "Campo obrigatório"
                page.update()
                return
            if not campo_descricao.value:
                campo_descricao.error_text = "Campo obrigatório"
                page.update()
                return

            novo_id = registrar_reclamacao(campo_titulo.value, campo_descricao.value)
            if novo_id:
                mostrar_mensagem(f"✅ Reclamação #{novo_id} registrada com sucesso!")
                campo_titulo.value = ""
                campo_descricao.value = ""
                campo_titulo.error_text = None
                campo_descricao.error_text = None
            else:
                mostrar_mensagem("❌ Erro ao registrar reclamação.", "red")
            page.update()

        conteudo_area.controls.append(
            _card_wrapper("➕ Nova Reclamação", ft.Column([
                campo_titulo,
                campo_descricao,
                ft.ElevatedButton(
                    "Registrar Reclamação",
                    icon=ft.Icons.SAVE,
                    bgcolor=COR_PRIMARIA,
                    color="white",
                    width=250,
                    on_click=salvar,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                ),
            ], spacing=15))
        )
        page.update()

    # ---------- 3. PESQUISAR POR CÓDIGO ----------
    def pesquisar_view(e=None):
        conteudo_area.controls.clear()

        campo_codigo = ft.TextField(
            label="Código da Reclamação",
            width=300,
            border_radius=8,
            border_color=COR_PRIMARIA,
            focused_border_color=COR_PRIMARIA,
            input_filter=ft.NumbersOnlyInputFilter(),
        )
        resultado_container = ft.Column(spacing=10)

        def buscar(ev):
            resultado_container.controls.clear()
            if not campo_codigo.value:
                campo_codigo.error_text = "Informe o código"
                page.update()
                return

            campo_codigo.error_text = None
            rec = buscar_por_codigo(int(campo_codigo.value))

            if rec:
                id_rec, titulo_rec, descricao_rec, status_rec, data_rec = rec
                data_formatada = str(data_rec)[:16] if data_rec else "—"
                resultado_container.controls.append(
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Text(f"Reclamação #{id_rec}", size=18, weight="bold", color=COR_PRIMARIA),
                                _status_chip(status_rec if status_rec else "Pendente"),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Divider(height=1, color="#ddd"),
                            ft.Text("Título:", size=12, color="grey", weight="bold"),
                            ft.Text(titulo_rec, size=14),
                            ft.Text("Descrição:", size=12, color="grey", weight="bold"),
                            ft.Text(descricao_rec, size=14),
                            ft.Text(f"Data de Criação: {data_formatada}", size=12, color="grey"),
                        ], spacing=8),
                        bgcolor="#f8f9ff",
                        border_radius=10,
                        padding=20,
                        border=ft.border.all(1, "#ddd"),
                    )
                )
            else:
                resultado_container.controls.append(
                    ft.Text("⚠️ Nenhuma reclamação encontrada com esse código.", color=COR_ERRO, size=14)
                )
            page.update()

        conteudo_area.controls.append(
            _card_wrapper("🔍 Pesquisar Reclamação", ft.Column([
                ft.Row([
                    campo_codigo,
                    ft.ElevatedButton(
                        "Buscar",
                        icon=ft.Icons.SEARCH,
                        bgcolor=COR_PRIMARIA,
                        color="white",
                        on_click=buscar,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                    ),
                ], spacing=10),
                resultado_container,
            ], spacing=15))
        )
        page.update()

    # ---------- 4. ATUALIZAR RECLAMAÇÃO ----------
    def atualizar_view(e=None):
        conteudo_area.controls.clear()

        campo_codigo = ft.TextField(
            label="Código da Reclamação",
            width=300,
            border_radius=8,
            border_color=COR_PRIMARIA,
            focused_border_color=COR_PRIMARIA,
            input_filter=ft.NumbersOnlyInputFilter(),
        )
        form_container = ft.Column(spacing=15)

        def carregar(ev):
            form_container.controls.clear()
            if not campo_codigo.value:
                campo_codigo.error_text = "Informe o código"
                page.update()
                return

            campo_codigo.error_text = None
            rec = buscar_por_codigo(int(campo_codigo.value))

            if not rec:
                form_container.controls.append(
                    ft.Text("⚠️ Reclamação não encontrada.", color=COR_ERRO, size=14)
                )
                page.update()
                return

            id_rec, titulo_rec, descricao_rec, status_rec, data_rec = rec

            campo_titulo = ft.TextField(
                label="Título", value=titulo_rec, width=650,
                border_radius=8, border_color=COR_PRIMARIA, focused_border_color=COR_PRIMARIA,
            )
            campo_descricao = ft.TextField(
                label="Descrição", value=descricao_rec, width=650,
                multiline=True, min_lines=4, max_lines=8,
                border_radius=8, border_color=COR_PRIMARIA, focused_border_color=COR_PRIMARIA,
            )
            campo_status = ft.Dropdown(
                label="Status",
                width=300,
                value=status_rec if status_rec else "Pendente",
                options=[
                    ft.dropdown.Option("Pendente"),
                    ft.dropdown.Option("Em Andamento"),
                    ft.dropdown.Option("Resolvida"),
                ],
                border_radius=8,
                border_color=COR_PRIMARIA,
                focused_border_color=COR_PRIMARIA,
            )

            def salvar_atualizacao(ev2):
                if not campo_titulo.value:
                    campo_titulo.error_text = "Campo obrigatório"
                    page.update()
                    return
                if not campo_descricao.value:
                    campo_descricao.error_text = "Campo obrigatório"
                    page.update()
                    return

                linhas = atualizar_reclamacao(
                    id_rec, campo_titulo.value, campo_descricao.value, campo_status.value
                )
                if linhas >= 0:
                    mostrar_mensagem(f"✅ Reclamação #{id_rec} atualizada com sucesso!")
                else:
                    mostrar_mensagem("❌ Erro ao atualizar reclamação.", "red")
                page.update()

            form_container.controls.extend([
                ft.Text(f"Editando Reclamação #{id_rec}", size=16, weight="bold", color=COR_PRIMARIA),
                campo_titulo,
                campo_descricao,
                campo_status,
                ft.ElevatedButton(
                    "Salvar Alterações",
                    icon=ft.Icons.SAVE,
                    bgcolor=COR_SUCESSO,
                    color="white",
                    width=250,
                    on_click=salvar_atualizacao,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                ),
            ])
            page.update()

        conteudo_area.controls.append(
            _card_wrapper("✏️ Atualizar Reclamação", ft.Column([
                ft.Row([
                    campo_codigo,
                    ft.ElevatedButton(
                        "Carregar",
                        icon=ft.Icons.DOWNLOAD,
                        bgcolor=COR_PRIMARIA,
                        color="white",
                        on_click=carregar,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                    ),
                ], spacing=10),
                form_container,
            ], spacing=15))
        )
        page.update()

    # ---------- 5. REMOVER RECLAMAÇÃO ----------
    def remover_view(e=None):
        conteudo_area.controls.clear()

        campo_codigo = ft.TextField(
            label="Código da Reclamação",
            width=300,
            border_radius=8,
            border_color=COR_PRIMARIA,
            focused_border_color=COR_PRIMARIA,
            input_filter=ft.NumbersOnlyInputFilter(),
        )
        info_container = ft.Column(spacing=10)

        def buscar_para_remover(ev):
            info_container.controls.clear()
            if not campo_codigo.value:
                campo_codigo.error_text = "Informe o código"
                page.update()
                return

            campo_codigo.error_text = None
            rec = buscar_por_codigo(int(campo_codigo.value))

            if not rec:
                info_container.controls.append(
                    ft.Text("⚠️ Reclamação não encontrada.", color=COR_ERRO, size=14)
                )
                page.update()
                return

            id_rec, titulo_rec, descricao_rec, status_rec, data_rec = rec

            def confirmar_remocao(ev2):
                linhas = remover_reclamacao(id_rec)
                if linhas > 0:
                    mostrar_mensagem(f"✅ Reclamação #{id_rec} removida com sucesso!")
                    info_container.controls.clear()
                    campo_codigo.value = ""
                else:
                    mostrar_mensagem("❌ Erro ao remover reclamação.", "red")
                page.update()

            info_container.controls.extend([
                ft.Container(
                    content=ft.Column([
                        ft.Text(f"Reclamação #{id_rec}", size=16, weight="bold", color=COR_ERRO),
                        ft.Text(f"Título: {titulo_rec}", size=14),
                        ft.Text(f"Status: {status_rec}", size=14),
                    ], spacing=5),
                    bgcolor="#fff3f3",
                    border_radius=10,
                    padding=15,
                    border=ft.border.all(1, "#ffcdd2"),
                ),
                ft.Text("⚠️ Esta ação não pode ser desfeita!", size=13, color=COR_AVISO, weight="bold"),
                ft.ElevatedButton(
                    "Confirmar Remoção",
                    icon=ft.Icons.DELETE_FOREVER,
                    bgcolor=COR_ERRO,
                    color="white",
                    width=250,
                    on_click=confirmar_remocao,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                ),
            ])
            page.update()

        conteudo_area.controls.append(
            _card_wrapper("🗑️ Remover Reclamação", ft.Column([
                ft.Row([
                    campo_codigo,
                    ft.ElevatedButton(
                        "Buscar",
                        icon=ft.Icons.SEARCH,
                        bgcolor=COR_PRIMARIA,
                        color="white",
                        on_click=buscar_para_remover,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                    ),
                ], spacing=10),
                info_container,
            ], spacing=15))
        )
        page.update()

    # ---------- 6. TOTAL DE RECLAMAÇÕES ----------
    def total_view(e=None):
        conteudo_area.controls.clear()
        total = contar_reclamacoes()

        conteudo_area.controls.append(
            _card_wrapper("📊 Estatísticas", ft.Column([
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.ANALYTICS, size=50, color=COR_PRIMARIA),
                        ft.Text("Total de Reclamações", size=16, color="grey"),
                        ft.Text(str(total), size=52, weight="bold", color=COR_PRIMARIA),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
                    alignment=ft.Alignment(0, 0),
                    padding=30,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        )
        page.update()

    # ---------- 7. SAIR DO SISTEMA ----------
    def sair_sistema(e=None):
        page.route = "/"
        page.on_route_change(None)

    # ========================
    # MENU LATERAL (SIDEBAR)
    # ========================
    menu_selecionado = {"valor": 0}

    def criar_menu_item(icone, texto, indice, callback):
        is_selected = menu_selecionado["valor"] == indice

        return ft.Container(
            content=ft.Row([
                ft.Icon(icone, size=20, color="white" if is_selected else "#ffffffaa"),
                ft.Text(texto, size=13, color="white" if is_selected else "#ffffffaa", weight="bold" if is_selected else None),
            ], spacing=12),
            padding=ft.padding.symmetric(horizontal=16, vertical=12),
            border_radius=8,
            bgcolor="#ffffff22" if is_selected else "transparent",
            on_click=lambda e, idx=indice, cb=callback: selecionar_menu(idx, cb),
            on_hover=lambda e: None,
            ink=True,
        )

    def selecionar_menu(indice, callback):
        menu_selecionado["valor"] = indice
        atualizar_sidebar()
        callback()

    sidebar_column = ft.Column(spacing=4)

    def atualizar_sidebar():
        sidebar_column.controls.clear()
        items = [
            (ft.Icons.LIST_ALT, "Listar Reclamações", 0, listar_view),
            (ft.Icons.ADD_CIRCLE_OUTLINE, "Nova Reclamação", 1, registrar_view),
            (ft.Icons.SEARCH, "Pesquisar por Código", 2, pesquisar_view),
            (ft.Icons.EDIT_NOTE, "Atualizar Reclamação", 3, atualizar_view),
            (ft.Icons.DELETE_OUTLINE, "Remover Reclamação", 4, remover_view),
            (ft.Icons.BAR_CHART, "Total de Reclamações", 5, total_view),
        ]
        for icone, texto, indice, callback in items:
            sidebar_column.controls.append(criar_menu_item(icone, texto, indice, callback))

        sidebar_column.controls.append(ft.Divider(color="#ffffff33", height=20))
        sidebar_column.controls.append(
            criar_menu_item(ft.Icons.LOGOUT, "Sair do Sistema", 99, sair_sistema)
        )
        page.update()

    sidebar = ft.Container(
        content=ft.Column([
            # Logo / Header do sidebar
            ft.Container(
                content=ft.Column([
                    ft.Icon(ft.Icons.HEADSET_MIC, size=36, color="white"),
                    ft.Text("Ouvidoria", size=20, weight="bold", color="white"),
                    ft.Text("Unifacisa", size=12, color="#ffffffaa"),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
                padding=ft.padding.only(top=25, bottom=20),
            ),
            ft.Divider(color="#ffffff33", height=1),
            ft.Container(content=sidebar_column, padding=ft.padding.only(top=10)),
        ], spacing=0),
        width=230,
        bgcolor=COR_PRIMARIA,
        border_radius=ft.border_radius.only(top_right=16, bottom_right=16),
        padding=ft.padding.symmetric(horizontal=12),
        shadow=ft.BoxShadow(blur_radius=12, color="#00000033", offset=ft.Offset(2, 0)),
    )

    # ========================
    # HEADER SUPERIOR
    # ========================
    header = ft.Container(
        content=ft.Row([
            ft.Text("Sistema de Ouvidoria", size=22, weight="bold", color=COR_PRIMARIA),
            ft.Row([
                ft.Icon(ft.Icons.PERSON, color=COR_PRIMARIA, size=20),
                ft.Text("Administrador", size=13, color="grey"),
            ], spacing=6),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        bgcolor=COR_CARD_BG,
        padding=ft.padding.symmetric(horizontal=30, vertical=16),
        border_radius=12,
        shadow=ft.BoxShadow(blur_radius=6, color="#0000000d", offset=ft.Offset(0, 2)),
    )

    # ========================
    # LAYOUT PRINCIPAL
    # ========================
    atualizar_sidebar()
    listar_view()  # Tela inicial: listar reclamações

    layout = ft.Row([
        sidebar,
        ft.Column([
            header,
            ft.Container(content=conteudo_area, padding=ft.padding.only(top=5)),
        ], expand=True, spacing=15, scroll=ft.ScrollMode.AUTO),
    ], expand=True, spacing=0)

    page.overlay.append(mensagem_snack)

    return ft.Container(
        content=layout,
        expand=True,
        padding=0,
    )
