import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes
from services.mascotas_service import MascotasService
from session_state import set_state, get_state, remove_state


def vista_feed(page: ft.Page):

    # Lee categoria inicial si viene de un sub-feed
    cat_inicial = get_state(page, "categoria_inicial") or "Todos"
    remove_state(page, "categoria_inicial")

    es_invitado = get_state(page, "modo_invitado") or False

    estado = {"categoria_actual": cat_inicial}

    assets_categorias = {
        "Todos": "assets/todos copy.png",
        "Perro": "assets/perro.png",
        "Gato":  "assets/gato.png",
        "Otros": "assets/otros.png",
    }

    fila_categorias = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=15)

    grid_mascotas = ft.GridView(
        expand=True,
        runs_count=2,
        max_extent=200,
        child_aspect_ratio=0.7,
        spacing=15,
        run_spacing=15,
        padding=ft.Padding(20, 10, 20, 10),
    )

    def renderizar_categorias():
        fila_categorias.controls.clear()
        for nombre_cat, ruta_img in assets_categorias.items():
            es_activo = (nombre_cat == estado["categoria_actual"])
            widget = Componentes.item_categoria(
                nombre=nombre_cat,
                imagen_src=ruta_img,
                es_activo=es_activo,
                on_click=lambda _, cat=nombre_cat: cambiar_categoria(cat)
            )
            fila_categorias.controls.append(widget)
        try:
            fila_categorias.update()
        except Exception:
            pass

    def cambiar_categoria(nueva_categoria):
        estado["categoria_actual"] = nueva_categoria
        renderizar_categorias()
        cargar_mascotas(categoria=nueva_categoria)

    def ver_detalle(mascota_data):
        set_state(page, "mascota_id", mascota_data["pet_id"])
        page.go("/detalle")

    def cargar_mascotas(categoria=None, busqueda=None):
        filtros = {}
        cat_filtro = categoria if categoria else estado["categoria_actual"]
        if cat_filtro and cat_filtro != "Todos":
            filtros["especie"] = cat_filtro
        if busqueda:
            filtros["q"] = busqueda

        try:
            datos = MascotasService.obtener_mascotas(filtros)
        except Exception:
            datos = []

        grid_mascotas.controls.clear()
        if not datos:
            grid_mascotas.controls.append(
                ft.Container(
                    padding=40,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Image(src="assets/cajavacia.svg", width=100, height=100),
                            ft.Text("No se encontraron mascotas",
                                    color=Colores.TEXTO_SECUNDARIO,
                                    font_family=Fuentes.REGULAR)
                        ]
                    )
                )
            )
        else:
            for mascota in datos:
                card = Componentes.tarjeta_mascota(
                    data=mascota,
                    on_click_card=ver_detalle
                )
                grid_mascotas.controls.append(card)
        try:
            grid_mascotas.update()
        except Exception:
            pass

    # --- BANNER INVITADO ---
    def ir_a_registro(e):
        remove_state(page, "modo_invitado")
        page.go("/registro")

    banner_invitado = ft.Container(
        visible=es_invitado,
        bgcolor="#FFF8E1",
        padding=ft.Padding(16, 10, 16, 10),
        border=ft.Border(bottom=ft.BorderSide(1, "#FFE082")),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=8,
                    expand=True,
                    controls=[
                        ft.Icon(ft.Icons.PERSON_OUTLINE, color="#856404", size=18),
                        ft.Text(
                            "Modo invitado — funciones limitadas",
                            size=12,
                            color="#856404",
                            font_family=Fuentes.REGULAR,
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=Colores.PRIMARIO,
                    border_radius=20,
                    padding=ft.Padding(12, 5, 12, 5),
                    on_click=ir_a_registro,
                    ink=True,
                    content=ft.Text(
                        "Regístrate",
                        size=12,
                        color="white",
                        weight=ft.FontWeight.BOLD,
                    ),
                ),
            ],
        ),
    )

    # --- HEADER ---
    campo_busqueda = ft.TextField(
        hint_text="Buscar por nombre, raza o tipo...",
        prefix_icon=ft.Icons.SEARCH,
        bgcolor=Colores.INPUT_BG,
        border_radius=10,
        border_width=0,
        text_style=Estilos.texto_regular(),
        on_submit=lambda e: cargar_mascotas(busqueda=e.control.value),
    )

    header = ft.Container(
        padding=ft.Padding(20, 10, 20, 10),
        content=ft.Column([
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    Estilos.crear_logo(),
                    ft.Container(
                        content=ft.Image(
                            src="assets/Notification.svg",
                            width=24, height=24,
                            color=Colores.PRIMARIO
                        ),
                        on_click=lambda _: print("Notificaciones")
                    )
                ]
            ),
            campo_busqueda,
        ])
    )

    # --- BOTTOM NAV ---
    bottom_nav = ft.Container(
        bgcolor=Colores.FONDO,
        padding=ft.Padding(10, 10, 10, 25),
        border=ft.Border(top=ft.BorderSide(1, Colores.GRIS_CLARO)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                Componentes.boton_navegacion(
                    icono_src="assets/home-2.svg",
                    activo=True,
                    on_click=lambda _: page.go("/feed")
                ),
                Componentes.boton_navegacion(
                    icono_src="assets/Group-2.svg",
                    activo=False,
                    on_click=lambda _: print("Explorar")
                ),
                Componentes.boton_navegacion(
                    icono_src="assets/Chat.svg",
                    activo=False,
                    on_click=lambda _: (
                        page.go("/login_email") if es_invitado
                        else print("Chat")
                    )
                ),
                Componentes.boton_navegacion(
                    icono_src="assets/Profile.svg",
                    activo=False,
                    on_click=lambda _: (
                        page.go("/login_email") if es_invitado
                        else print("Perfil")
                    )
                ),
            ]
        )
    )

    renderizar_categorias()
    cargar_mascotas()

    return ft.View(
        route="/feed",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    banner_invitado,
                    header,
                    ft.Container(padding=ft.Padding(20, 0, 20, 0), content=fila_categorias),
                    ft.Container(
                        padding=ft.Padding(20, 10, 20, 0),
                        content=ft.Text("Explorar", style=Estilos.subtitulo_bold(size=20))
                    ),
                    grid_mascotas,
                    bottom_nav
                ]
            )
        ]
    )