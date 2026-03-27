import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes
from services.mascotas_service import MascotasService


def vista_panel_refugio(page: ft.Page):
    """
    Panel Admin del Refugiante.
    CU-06: Publicar Mascota (botón +)
    CU-07: Gestionar Mascotas — Editar / Dar de baja
    """

    lista_mascotas = ft.Column(spacing=12, scroll=ft.ScrollMode.AUTO, expand=True)
    texto_estado = ft.Text("", color="green", size=13)

    def cargar_lista():
        lista_mascotas.controls.clear()
        mascotas = MascotasService.obtener_todas_mascotas_admin()

        if not mascotas:
            lista_mascotas.controls.append(
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    padding=40,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Image(src="assets/cajavacia.svg", width=100, height=100),
                            ft.Text(
                                "Aún no hay mascotas registradas",
                                color=Colores.TEXTO_SECUNDARIO,
                                font_family=Fuentes.REGULAR,
                            ),
                        ],
                    ),
                )
            )
        else:
            for m in mascotas:
                lista_mascotas.controls.append(_tarjeta_admin(m))

        try:
            lista_mascotas.update()
        except Exception:
            pass

    def _tarjeta_admin(m):
        color_badge = "#2ecc71" if m.get("estatus") == "Disponible" else "#e74c3c"

        def confirmar_eliminar(e, mascota=m):
            dialogo_confirmar = ft.AlertDialog(
                modal=True,
                title=ft.Text("¿Dar de baja?", style=Estilos.subtitulo_bold()),
                content=ft.Text(
                    f"Se eliminará a '{mascota['nombre']}' del sistema.\nEsta acción queda registrada en el log.",
                    font_family=Fuentes.REGULAR,
                    size=14,
                    color=Colores.TEXTO_SECUNDARIO,
                ),
                actions=[
                    ft.TextButton(
                        "Cancelar",
                        style=ft.ButtonStyle(color=Colores.GRIS_MEDIO),
                        on_click=lambda _: _cerrar_dialogo(dialogo_confirmar),
                    ),
                    ft.Container(
                        bgcolor="#e74c3c",
                        border_radius=10,
                        padding=ft.Padding(14, 8, 14, 8),
                        on_click=lambda _, pet=mascota: _eliminar(pet, dialogo_confirmar),
                        content=ft.Text("Eliminar", color="white", weight=ft.FontWeight.BOLD, size=14),
                    ),
                ],
                actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            )
            page.dialog = dialogo_confirmar
            dialogo_confirmar.open = True
            page.update()

        def _eliminar(mascota, dialogo):
            _cerrar_dialogo(dialogo)
            exito, msg = MascotasService.eliminar_mascota(mascota["pet_id"])
            texto_estado.value = msg
            texto_estado.color = "green" if exito else "red"
            cargar_lista()
            page.update()

        def _cerrar_dialogo(dialogo):
            dialogo.open = False
            page.update()

        img_src = m.get("main_image_url") or "assets/placeholder.png"

        return ft.Container(
            bgcolor=Colores.FONDO,
            border_radius=14,
            padding=12,
            shadow=ft.BoxShadow(blur_radius=8, color=Colores.SOMBRA_TARJETA),
            content=ft.Row(
                spacing=14,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    # Foto miniatura
                    ft.Container(
                        width=70,
                        height=70,
                        border_radius=10,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=ft.Image(src=img_src, width=70, height=70, fit="cover"),
                    ),
                    # Info
                    ft.Column(
                        expand=True,
                        spacing=4,
                        controls=[
                            ft.Text(m.get("nombre", ""), style=Estilos.subtitulo_bold(size=15)),
                            ft.Text(
                                f"{m.get('especie', '')} • {m.get('raza', '')}",
                                size=12,
                                color=Colores.TEXTO_SECUNDARIO,
                                font_family=Fuentes.REGULAR,
                            ),
                            ft.Container(
                                bgcolor=color_badge,
                                border_radius=20,
                                padding=ft.Padding(8, 2, 8, 2),
                                content=ft.Text(
                                    m.get("estatus", ""),
                                    color="white",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                ),
                            ),
                        ],
                    ),
                    # Botón eliminar
                    ft.IconButton(
                        icon=ft.Icons.DELETE_OUTLINE,
                        icon_color="#e74c3c",
                        icon_size=22,
                        tooltip="Dar de baja",
                        on_click=confirmar_eliminar,
                    ),
                ],
            ),
        )

    # ── HEADER ──────────────────────────────────────────────────────────────

    header = ft.Container(
        padding=ft.Padding(20, 10, 20, 10),
        bgcolor=Colores.PRIMARIO,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=2,
                    controls=[
                        ft.Text("Panel Refugio", size=22, weight=ft.FontWeight.BOLD, color="white"),
                        ft.Text("Gestión de mascotas", size=13, color="#aabbcc", font_family=Fuentes.REGULAR),
                    ],
                ),
                ft.IconButton(
                    icon=ft.Icons.LOGOUT,
                    icon_color="white",
                    tooltip="Cerrar sesión",
                    on_click=lambda _: page.go("/opciones"),
                ),
            ],
        ),
    )

    # ── FAB — Nueva Mascota (CU-06) ──────────────────────────────────────────

    fab = ft.FloatingActionButton(
        icon=ft.Icons.ADD,
        bgcolor=Colores.SECUNDARIO,
        foreground_color=Colores.PRIMARIO,
        tooltip="Publicar nueva mascota",
        on_click=lambda _: page.go("/publicar_mascota"),
    )

    # Cargar datos al iniciar
    cargar_lista()

    return ft.View(
        route="/panel_refugio",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        floating_action_button=fab,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    Componentes.barra_sistema(color_items="white"),
                    header,
                    ft.Container(
                        padding=ft.Padding(20, 16, 20, 0),
                        content=ft.Text("Mis mascotas", style=Estilos.subtitulo_bold(size=18)),
                    ),
                    ft.Container(
                        padding=ft.Padding(20, 8, 20, 0),
                        content=texto_estado,
                    ),
                    ft.Container(
                        expand=True,
                        padding=ft.Padding(20, 8, 20, 16),
                        content=lista_mascotas,
                    ),
                ],
            )
        ],
    )
