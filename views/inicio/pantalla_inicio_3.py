import flet as ft

def vista_inicio3(page: ft.Page):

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

    # --- 2. Imagen Superior ---
    top_image_container = ft.Stack(
        controls=[
            ft.Image(
                src="inicio3.jpg", # Asegúrate de tener esta imagen en la carpeta assets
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
        spacing=15,
        controls=[
            ft.Text("¡Busca!", size=28, weight="w800", color="#1a1a1a"),
            ft.Text(
                "Tu próxima mascota te está esperando, encuentra a tu compañer@ ideal",
                size=16,
                color="#666666",
                text_align="center",
            )
        ]
    )

    # --- 4. Footer de Navegación ---

    # Botón Saltar -> Va a inicio 5 (Login/Registro)
    btn_skip = ft.TextButton(
        "Saltar",
        style=ft.ButtonStyle(
            color="#888888",
            text_style=ft.TextStyle(size=16, weight="w500")
        ),
        on_click=lambda _: page.go("/opciones") # <--- CORREGIDO: Antes decía /inicio5
    )

    # Paginación (CORREGIDA: Ahora el activo es el de en medio)
    pagination = ft.Row(
        spacing=6,
        controls=[
            ft.Container(width=6, height=6, border_radius=3, bgcolor="#dddddd"),  # Inactivo
            ft.Container(width=24, height=6, border_radius=3, bgcolor="#3b4d5b"), # Activo (ESTE ES EL CAMBIO)
            ft.Container(width=6, height=6, border_radius=3, bgcolor="#dddddd"),  # Inactivo
        ]
    )

    # Botón Circular Siguiente -> Va a inicio 4
    btn_next_circle = ft.Container(
        on_click=lambda _: page.go("/inicio4"),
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
        expand=True,
        padding=ft.Padding(30, 30, 30, 40),
        content=ft.Column(
            alignment="spaceBetween",
            controls=[
                text_area,
                nav_footer
            ]
        )
    )

    # --- 6. Indicador Home ---
    home_indicator = ft.Container(
        alignment=ft.Alignment(0, 1),
        height=20,
        bgcolor="white",
        padding=ft.Padding(0, 0, 0, 8),
        content=ft.Container(width=135, height=5, bgcolor="black", border_radius=10)
    )

    # --- RETORNO DE LA VISTA ---
    return ft.View(
        route="/inicio3", # <--- CORREGIDO: Decía /inicio2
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