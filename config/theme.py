import flet as ft

class Colores:
    PRIMARIO = "#001a35"
    SECUNDARIO = "#ffb700"
    FONDO = "#FFFFFF"
    TEXTO_PRIMARIO = "#1a1a1a"
    TEXTO_SECUNDARIO = "#666666"
    INPUT_BG = "#f5f5f5"
    FONDO_PANTALLA = "#f8f8f8"
    GRIS_CLARO = "#eeeeee"
    GRIS_MEDIO = "#9e9e9e"
    ICONO_INACTIVO = "#cccccc"
    SOMBRA_ACTIVA = "#33001a35"
    SOMBRA_TARJETA = "#0D000000"

class Fuentes:
    CHOCHA = "Poppins-Black"
    NEGRILLA = "Poppins-Bold"
    REGULAR = "Poppins-Regular"

def aplicar_configuracion_global(page: ft.Page):
    page.window_width = 375
    page.window_height = 812
    page.window_resizable = False
    page.bgcolor = Colores.PRIMARIO
    page.title = "AdoptaMX"
    page.fonts = {
        Fuentes.CHOCHA: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Black.ttf",
        Fuentes.NEGRILLA: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Bold.ttf",
        Fuentes.REGULAR: "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Regular.ttf",
    }
    page.theme = ft.Theme(font_family=Fuentes.NEGRILLA, visual_density=ft.VisualDensity.COMFORTABLE)

class Estilos:
    @staticmethod
    def titulo_choncho(size=32, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.W_900, font_family=Fuentes.CHOCHA, color=color, letter_spacing=-1.2)

    @staticmethod
    def subtitulo_bold(size=18, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.BOLD, font_family=Fuentes.NEGRILLA, color=color)

    @staticmethod
    def texto_regular(size=14, color=Colores.TEXTO_PRIMARIO):
        return ft.TextStyle(size=size, weight=ft.FontWeight.NORMAL, font_family=Fuentes.REGULAR, color=color)

    @staticmethod
    def crear_logo():
        return ft.Text(
            spans=[
                ft.TextSpan("Adopta", Estilos.titulo_choncho(size=28, color=Colores.PRIMARIO)),
                ft.TextSpan("MX", Estilos.titulo_choncho(size=28, color=Colores.SECUNDARIO)),
            ]
        )

    @staticmethod
    def subtitulo(size=16, color=Colores.GRIS_MEDIO):
        """Texto gris para descripciones debajo de títulos"""
        return ft.TextStyle(
            size=size,
            weight=ft.FontWeight.NORMAL,
            color=color,
            font_family=Fuentes.REGULAR
        )

    @staticmethod
    def texto_negrita(size=14, color=Colores.TEXTO_PRIMARIO):
        """Texto resaltado para etiquetas de formularios"""
        return ft.TextStyle(
            size=size,
            weight=ft.FontWeight.BOLD,
            color=color,
            font_family=Fuentes.REGULAR
        )

class Componentes:

    @staticmethod
    def barra_sistema(color_items="black"):
        """
        Barra de estado actualizada con padding 25px laterales y 14px verticales.
        Iconos tamaño 18 y texto tamaño 15.
        """
        return ft.Container(
            # Padding exacto: Izquierda 25, Arriba 14, Derecha 25, Abajo 14
            padding=ft.Padding(left=25, top=14, right=25, bottom=14),
            content=ft.Row(
                # Usamos la constante segura en lugar de string "spaceBetween"
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    # Hora
                    ft.Text(
                        "9:41",
                        color=color_items,
                        weight=ft.FontWeight.BOLD,
                        size=15
                    ),
                    # Iconos
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.SIGNAL_CELLULAR_ALT, color=color_items, size=18),
                            ft.Icon(ft.Icons.WIFI, color=color_items, size=18),
                            ft.Icon(ft.Icons.BATTERY_FULL, color=color_items, size=18)
                        ]
                    )
                ]
            )
        )

    @staticmethod
    def header_atras(on_click):
        return ft.Container(
            # Usamos ft.Padding (Mayúscula) para evitar warnings
            padding=ft.Padding(left=20, top=10, right=0, bottom=0),

            # CORRECCIÓN AQUÍ: Usamos coordenadas (-1, 0) en lugar de center_left
            alignment=ft.Alignment(-1, 0),

            content=ft.IconButton(
                icon=ft.Icons.ARROW_BACK_IOS,
                icon_size=20,
                icon_color=Colores.PRIMARIO,
                on_click=on_click,
                tooltip="Regresar"
            )
        )

    @staticmethod
    def tarjeta_mascota(data, on_click_card):
        imagen_url = data.get('main_image_url', "")
        if not imagen_url: imagen_url = "assets/placeholder.png"

        return ft.Container(
            bgcolor=Colores.FONDO,
            border_radius=15,
            padding=10,
            shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_TARJETA),
            on_click=lambda _: on_click_card(data),
            content=ft.Column(
                spacing=5,
                controls=[
                    ft.Stack([
                        ft.Image(
                            src=imagen_url,
                            width=200, height=140,
                            fit="cover",
                            border_radius=10
                        ),
                        # Icono de Favoritos (Corregido: heart.svg)
                        ft.Container(
                            top=5, right=5,
                            content=ft.Image(
                                src="assets/heart.svg", # SIN PREFIJO icon_
                                width=24, height=24,
                                fit="contain",
                                color="red"
                            ),
                            on_click=lambda e: print("Favorito clickeado")
                        )
                    ]),
                    ft.Text(data['nombre'], style=Estilos.subtitulo_bold(size=16)),
                    ft.Text(data['raza'], size=12, color=Colores.TEXTO_SECUNDARIO, font_family=Fuentes.REGULAR),
                    ft.Container(
                        bgcolor="#f0f0f0",
                        padding=5,
                        border_radius=5,
                        content=ft.Text(f"{data['edad_anios']} años", size=10, color=Colores.TEXTO_SECUNDARIO)
                    )
                ]
            )
        )

    @staticmethod
    def item_categoria(nombre, imagen_src, es_activo, on_click):
        borde = ft.Border.all(2, Colores.PRIMARIO) if es_activo else ft.Border.all(1, Colores.GRIS_CLARO)
        color_texto = Colores.PRIMARIO if es_activo else Colores.TEXTO_SECUNDARIO
        fuente_texto = Fuentes.NEGRILLA if es_activo else Fuentes.REGULAR
        color_tinta = Colores.PRIMARIO if es_activo else Colores.GRIS_MEDIO

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        width=60, height=60,
                        bgcolor=Colores.FONDO,
                        border_radius=15,
                        border=borde,
                        alignment=ft.Alignment(0, 0),
                        content=ft.Image(
                            src=imagen_src,
                            width=30, height=30,
                            fit="contain",
                            color=color_tinta # Aplica color solo si es activo, sino respeta el PNG original
                            # SIN COLOR para respetar el PNG original
                        ),
                        on_click=on_click
                    ),
                    ft.Text(nombre, size=12, font_family=fuente_texto, color=color_texto)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
            )
        )


    @staticmethod
    def boton_navegacion(icono_src, activo, on_click):
        color_icono = Colores.PRIMARIO if activo else Colores.GRIS_MEDIO

        return ft.Container(
            content=ft.Image(
                src=icono_src,
                width=24,
                height=24,
                color=color_icono # Mantenemos el color para que se vea
            ),
            padding=10,         # Damos un poco de aire para que sea fácil de tocar con el dedo
            border_radius=ft.BorderRadius.all(50), # Redondeado por si quieres ponerle efecto de click
            on_click=on_click,  # Aquí está la magia del botón
            ink=True,           # Efecto de "onda" al hacer click (material design)
        )