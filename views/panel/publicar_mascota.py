import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes
from services.mascotas_service import MascotasService


def vista_publicar_mascota(page: ft.Page):
    """
    CU-06: Publicar Mascota (Alta)
    Formulario para que el Refugiante registre una nueva mascota.
    Al guardar → se inserta en DB con estatus 'Disponible' y se registra el Log.
    """

    # ── CAMPOS DEL FORMULARIO ────────────────────────────────────────────────

    def campo(hint, teclado=ft.KeyboardType.TEXT):
        return ft.TextField(
            hint_text=hint,
            border_radius=12,
            bgcolor=Colores.INPUT_BG,
            border_width=0,
            text_size=14,
            content_padding=14,
            keyboard_type=teclado,
            text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO),
        )

    input_nombre = campo("Nombre de la mascota")
    input_raza   = campo("Raza (ej. Labrador)")
    input_edad   = campo("Edad en años (ej. 2)", ft.KeyboardType.NUMBER)
    input_desc   = ft.TextField(
        hint_text="Descripción breve (temperamento, historia...)",
        border_radius=12,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        text_size=14,
        content_padding=14,
        multiline=True,
        min_lines=3,
        max_lines=5,
        text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO),
    )
    input_url_img = campo("URL de la foto (opcional)")

    # Dropdowns
    dd_especie = ft.Dropdown(
        hint_text="Especie",
        border_radius=12,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        content_padding=10,
        options=[
            ft.dropdown.Option("Perro"),
            ft.dropdown.Option("Gato"),
            ft.dropdown.Option("Otro"),
        ],
    )

    dd_genero = ft.Dropdown(
        hint_text="Género",
        border_radius=12,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        content_padding=10,
        options=[
            ft.dropdown.Option("M", "Macho"),
            ft.dropdown.Option("F", "Hembra"),
        ],
    )

    dd_tamanio = ft.Dropdown(
        hint_text="Tamaño",
        border_radius=12,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        content_padding=10,
        options=[
            ft.dropdown.Option("P", "Pequeño"),
            ft.dropdown.Option("M", "Mediano"),
            ft.dropdown.Option("G", "Grande"),
        ],
    )

    texto_error = ft.Text("", color="red", size=12)
    btn_guardar_ref = [None]  # para poder accederlo desde dentro del closure

    # ── LÓGICA DE GUARDADO ───────────────────────────────────────────────────

    def guardar(e):
        # Resetear error
        texto_error.value = ""

        nombre  = input_nombre.value.strip()
        especie = dd_especie.value
        raza    = input_raza.value.strip()
        genero  = dd_genero.value
        tamanio = dd_tamanio.value
        edad_str = input_edad.value.strip()
        desc    = input_desc.value.strip()
        url_img = input_url_img.value.strip()

        # Validaciones básicas
        if not nombre or not especie or not raza or not genero or not tamanio or not edad_str:
            texto_error.value = "Por favor completa todos los campos obligatorios."
            page.update()
            return

        try:
            edad = float(edad_str)
        except ValueError:
            texto_error.value = "La edad debe ser un número válido."
            page.update()
            return

        # Guardar en DB (CU-06: paso 5 — inserta con estatus 'Disponible')
        exito, mensaje = MascotasService.publicar_mascota(
            nombre=nombre,
            especie=especie,
            raza=raza,
            genero=genero,
            edad_anios=edad,
            tamanio=tamanio,
            descripcion=desc,
            main_image_url=url_img,
        )

        if exito:
            page.snack_bar = ft.SnackBar(ft.Text(mensaje), bgcolor="green")
            page.snack_bar.open = True
            # CU-06: paso 6 — regresar al panel y refrescar catálogo
            page.go("/panel_refugio")
        else:
            texto_error.value = f"Error: {mensaje}"

        page.update()

    # ── UI ────────────────────────────────────────────────────────────────────

    def etiqueta(texto):
        return ft.Text(texto, style=Estilos.texto_negrita(size=13))

    btn_guardar = ft.Container(
        bgcolor=Colores.PRIMARIO,
        border_radius=14,
        padding=ft.Padding(0, 16, 0, 16),
        alignment=ft.Alignment(0, 0),
        shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0, 4)),
        on_click=guardar,
        ink=True,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.PETS, color="white", size=18),
                ft.Text("Publicar Mascota", color="white", weight=ft.FontWeight.BOLD, size=16),
            ],
        ),
    )

    return ft.View(
        route="/publicar_mascota",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    Componentes.barra_sistema(color_items=Colores.PRIMARIO),
                    Componentes.header_atras(on_click=lambda _: page.go("/panel_refugio")),
                    ft.Container(
                        padding=ft.Padding(24, 10, 24, 40),
                        content=ft.Column(
                            spacing=14,
                            controls=[
                                ft.Text("Nueva Mascota", style=Estilos.titulo_choncho(size=28)),
                                ft.Text(
                                    "Completa los datos para publicarla en el catálogo.",
                                    size=13,
                                    color=Colores.TEXTO_SECUNDARIO,
                                    font_family=Fuentes.REGULAR,
                                ),
                                ft.Container(height=4),

                                etiqueta("Nombre *"),
                                input_nombre,

                                etiqueta("Especie *"),
                                dd_especie,

                                etiqueta("Raza *"),
                                input_raza,

                                ft.Row(
                                    spacing=12,
                                    controls=[
                                        ft.Column(expand=True, spacing=6, controls=[etiqueta("Género *"), dd_genero]),
                                        ft.Column(expand=True, spacing=6, controls=[etiqueta("Tamaño *"), dd_tamanio]),
                                    ],
                                ),

                                etiqueta("Edad (años) *"),
                                input_edad,

                                etiqueta("Descripción"),
                                input_desc,

                                etiqueta("URL de foto (opcional)"),
                                input_url_img,

                                texto_error,
                                ft.Container(height=8),
                                btn_guardar,
                            ],
                        ),
                    ),
                ],
            )
        ],
    )
