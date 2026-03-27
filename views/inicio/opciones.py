import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes
from session_state import set_state


def vista_opciones_ingreso(page: ft.Page):

    titulo = ft.Container(
        padding=ft.Padding(left=40, top=20, right=40, bottom=20),
        content=ft.Column([
            ft.Text("¡Hola!", style=Estilos.subtitulo_bold(size=20, color=Colores.SECUNDARIO), text_align=ft.TextAlign.CENTER),
            ft.Text("Quiero entrar como:", style=Estilos.titulo_choncho(size=32), text_align=ft.TextAlign.CENTER)
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

    imagen_mascotas = ft.Container(
        expand=True,
        content=ft.Image(
            src="assets/perro-gato.png",
            fit="contain",
            width=366,
            height=243,
            aspect_ratio=122/81,
        ),
        alignment=ft.Alignment(0, 0)
    )

    # --- BOTONES ---

    # 1. Adoptante (con cuenta)
    btn_adoptante = ft.Container(
        content=ft.Text("Soy Adoptante", size=16, font_family=Fuentes.NEGRILLA, color=Colores.PRIMARIO),
        alignment=ft.Alignment(0, 0),
        height=55,
        border=ft.Border.all(2, Colores.PRIMARIO),
        border_radius=12,
        on_click=lambda _: page.go("/login_email"),
        ink=True,
        bgcolor=Colores.FONDO
    )

    # 2. Refugio / Rescatista
    btn_refugiante = ft.Container(
        content=ft.Text("Soy Refugio / Rescatista", size=16, font_family=Fuentes.NEGRILLA, color=Colores.FONDO),
        alignment=ft.Alignment(0, 0),
        height=55,
        bgcolor=Colores.PRIMARIO,
        border_radius=12,
        on_click=lambda _: page.go("/login_refugio"),
        ink=True,
        shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0, 5))
    )

    # 3. Entrar como invitado
    def entrar_como_invitado(e):
        set_state(page, "modo_invitado", True)
        page.go("/feed")

    btn_invitado = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=6,
            controls=[
                ft.Icon(ft.Icons.PERSON_OUTLINE, color=Colores.GRIS_MEDIO, size=18),
                ft.Text(
                    "Entrar como invitado",
                    size=14,
                    font_family=Fuentes.REGULAR,
                    color=Colores.GRIS_MEDIO,
                ),
            ],
        ),
        alignment=ft.Alignment(0, 0),
        height=44,
        border_radius=12,
        on_click=entrar_como_invitado,
        ink=True,
    )

    # Separador con texto "o"
    separador = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(expand=True, height=1, bgcolor=Colores.GRIS_CLARO),
            ft.Container(
                padding=ft.Padding(10, 0, 10, 0),
                content=ft.Text("o", size=13, color=Colores.GRIS_MEDIO, font_family=Fuentes.REGULAR),
            ),
            ft.Container(expand=True, height=1, bgcolor=Colores.GRIS_CLARO),
        ],
    )

    return ft.View(
        route="/opciones_ingreso",
        padding=0,
        bgcolor=Colores.FONDO_PANTALLA,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    Componentes.barra_sistema(color_items=Colores.PRIMARIO),
                    Componentes.header_atras(on_click=lambda _: page.go("/inicio5")),
                    titulo,
                    imagen_mascotas,
                    ft.Container(
                        padding=ft.Padding(left=30, top=20, right=30, bottom=40),
                        content=ft.Column(
                            spacing=14,
                            controls=[
                                btn_adoptante,
                                btn_refugiante,
                                separador,
                                btn_invitado,
                                ft.Container(
                                    height=10,
                                    alignment=ft.Alignment(0, 0),
                                    content=ft.Container(
                                        width=135, height=5,
                                        bgcolor=Colores.TEXTO_PRIMARIO,
                                        border_radius=10,
                                        opacity=0.2
                                    )
                                )
                            ]
                        )
                    ),
                ]
            )
        ]
    )