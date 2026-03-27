import flet as ft

def vista_exito(page: ft.Page):

    # --- CONTENIDO CENTRAL ---
    contenido = ft.Column(
        alignment="center", # Centra verticalmente dentro de la columna
        horizontal_alignment="center", # Centra horizontalmente
        spacing=20,
        controls=[
             # Círculo verde con check
            ft.Container(
                width=120,
                height=120,
                bgcolor="#1a2ecc71", # Verde transparente
                border_radius=60,
                alignment=ft.Alignment(0, 0),
                content=ft.Icon(ft.Icons.CHECK_CIRCLE, size=100, color="#2ecc71"),
            ),
            ft.Text("¡Inicio de sesión\nexitoso!", size=28, weight="w900", color="#1a1a1a", text_align="center"),
            ft.Text("Redirigiendo...", size=14, color="#999999")
        ]
    )

    # --- BARRA SUPERIOR (Marca) ---
    # La ponemos en un contenedor aparte para que no interfiera con el centro
    header = ft.Container(
        padding=ft.Padding(0, 50, 0, 0), # Un poco de aire arriba
        content=ft.Row(
            alignment="center",
            controls=[
                ft.Text(spans=[ft.TextSpan("Adopta", ft.TextStyle(size=24, weight="w900", color="#081f37")), ft.TextSpan("MX", ft.TextStyle(size=24, weight="w900", color="#ffb700"))])
            ]
        )
    )

    # --- VISTA PRINCIPAL ---
    return ft.View(
        route="/exito",
        bgcolor="white",
        padding=20,
        # TRUCO MAESTRO: Estas dos líneas centran TODO el contenido de la vista
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[
            # Usamos un Stack para poner el Header arriba y el contenido en el centro
            ft.Column(
                expand=True,
                alignment="center", # Centrado vertical absoluto
                horizontal_alignment="center", # Centrado horizontal absoluto
                controls=[
                    header,      # Marca arriba (pero dentro del flujo centrado)
                    ft.Container(height=50), # Espacio
                    contenido    # El check verde
                ]
            )
        ]
    )