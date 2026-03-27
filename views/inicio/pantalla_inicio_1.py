import flet as ft

def vista_inicio1(page):
    # --- Componentes (Igual que antes) ---
    status_bar = ft.Container(
        padding=ft.Padding(25, 14, 25, 14),
        content=ft.Row(
            alignment="spaceBetween",
            controls=[
                ft.Text("9:41", color="black", weight="bold", size=15),
                ft.Row(spacing=6, controls=[ft.Icon(ft.Icons.SIGNAL_CELLULAR_ALT, color="black", size=18), ft.Icon(ft.Icons.WIFI, color="black", size=18), ft.Icon(ft.Icons.BATTERY_FULL, color="black", size=18)])
            ]
        )
    )

    image_container = ft.Container(
        expand=True,
        alignment=ft.Alignment(0, 1),
        content=ft.Image(src="inicio1.png", fit="contain", width=375)
    )

    # --- Botón con Lógica de Rutas ---
    btn_siguiente = ft.Container(
        width=325,
        padding=20,
        bgcolor="#081f37",
        border_radius=16,
        alignment=ft.Alignment(0, 0),
        # AQUÍ ESTÁ EL CAMBIO PROFESIONAL:
        # Usamos page.go() para navegar
        on_click=lambda _: page.go("/inicio2"),
        content=ft.Row(
            alignment="center",
            spacing=12,
            controls=[
                ft.Text("Siguiente", size=17, weight="bold", color="white"),
                ft.Icon(ft.Icons.ARROW_FORWARD, color="white", size=20)
            ]
        )
    )

    bottom_area = ft.Container(
        padding=ft.Padding(25, 10, 25, 40),
        bgcolor="white",
        width=375,
        content=ft.Column(
            horizontal_alignment="center",
            spacing=0,
            controls=[
                ft.Text("¡Bienvenido!", size=34, weight="w900", color="black"),
                ft.Container(height=50),
                btn_siguiente
            ]
        )
    )

    home_indicator = ft.Container(alignment=ft.Alignment(0, 1), height=34, padding=ft.Padding(0, 0, 0, 8), bgcolor="white", content=ft.Container(width=135, height=5, bgcolor="#e0e0e0", border_radius=10))

    # --- RETORNAMOS UNA VISTA (ft.View) ---
    # Esto le dice a Flet: "Esto es una pantalla independiente con la ruta /inicio1"
    return ft.View(
        route="/inicio1",
        bgcolor="white",
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[status_bar, image_container, bottom_area, home_indicator]
            )
        ]
    )