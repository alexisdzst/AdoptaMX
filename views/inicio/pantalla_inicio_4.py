import flet as ft

def vista_inicio4(page: ft.Page):

    # --- 1. Barra de Estado (Flotante) ---
    status_bar = ft.Container(
        padding=ft.Padding(25, 14, 25, 14),
        content=ft.Row(
            alignment="spaceBetween",
            controls=[
                ft.Text("9:41", color="black", weight="bold", size=15),
                ft.Row(
                    spacing=6,
                    controls=[
                        ft.Icon(ft.Icons.SIGNAL_CELLULAR_ALT, color="black", size=18),
                        ft.Icon(ft.Icons.WIFI, color="black", size=18),
                        ft.Icon(ft.Icons.BATTERY_FULL, color="black", size=18),
                    ]
                )
            ]
        )
    )

    # --- 2. Imagen Superior (55% de altura simulada ~ 446px) ---
    # Usamos Stack para que la barra de estado quede ENCIMA de la foto
    top_image_container = ft.Stack(
        controls=[
            ft.Image(
                src="inicio4.jpg", # Asegúrate de que tu imagen se llame así en assets
                width=375,
                height=446,
                fit="cover",
            ),
            status_bar
        ]
    )

    # --- 3. Textos Centrales ---
    text_area = ft.Column(
        horizontal_alignment="center",
        spacing=15, # Equivale al margin-bottom: 15px
        controls=[
            ft.Text("¡Busca!", size=28, weight="w800", color="#1a1a1a"),
            ft.Text(
                "AdoptaMX te ayuda a encontrar a tu compañer@ ideal, ¡adopta y cambia una vida!",
                size=16,
                color="#666666",
                text_align="center",
            )
        ]
    )

    # --- 4. Footer de Navegación ---

    # Botón Saltar -> Va a inicio 5
    btn_skip = ft.TextButton(
        "Saltar",
        style=ft.ButtonStyle(
            color="#888888",
            text_style=ft.TextStyle(size=16, weight="w500")
        ),
        on_click=lambda _: page.go("/opciones")
    )

    # Paginación (Puntos)
    pagination = ft.Row(
        spacing=6,
        controls=[
            ft.Container(width=24, height=6, border_radius=3, bgcolor="#3b4d5b"), # Activo
            ft.Container(width=6, height=6, border_radius=3, bgcolor="#dddddd"),  # Inactivo
            ft.Container(width=6, height=6, border_radius=3, bgcolor="#dddddd"),  # Inactivo
        ]
    )

    # Botón Circular Siguiente -> Va a inicio 3
    btn_next_circle = ft.Container(
        on_click=lambda _: page.go("/inicio5"),
        width=56,
        height=56,
        border_radius=28,
        bgcolor="#37525f",
        alignment=ft.Alignment(0, 0),
        shadow=ft.BoxShadow(blur_radius=10, color="#4d37525f"),
        content=ft.Icon(ft.Icons.ARROW_FORWARD, color="white", size=24)
    )

    nav_footer = ft.Row(
        alignment="spaceBetween",
        controls=[btn_skip, pagination, btn_next_circle]
    )

    # --- 5. Contenedor Blanco Inferior ---
    bottom_content = ft.Container(
        bgcolor="white",
        expand=True, # Toma todo el espacio sobrante abajo (flex: 1)
        padding=ft.Padding(30, 30, 30, 40), # Idéntico a tu CSS
        content=ft.Column(
            alignment="spaceBetween", # Separa textos y footer
            controls=[
                text_area,
                nav_footer
            ]
        )
    )

    # --- 6. Indicador de Inicio (Negro) ---
    home_indicator = ft.Container(
        alignment=ft.Alignment(0, 1),
        height=20,
        bgcolor="white",
        padding=ft.Padding(0, 0, 0, 8),
        content=ft.Container(width=135, height=5, bgcolor="black", border_radius=10)
    )

    # --- RETORNO DE LA VISTA COMPLETA ---
    return ft.View(
        route="/inicio2",
        padding=0,
        spacing=0,
        bgcolor="white",
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    top_image_container,
                    bottom_content,
                    home_indicator
                ]
            )
        ]
    )