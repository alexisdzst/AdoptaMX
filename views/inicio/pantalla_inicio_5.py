import flet as ft

def vista_inicio5(page: ft.Page):

    # --- 1. Barra de Estado ---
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

    # --- 2. Título "Inicia sesión para continuar" ---
    title_section = ft.Container(
        padding=ft.Padding(25, 10, 25, 10),
        width=375,
        alignment=  ft.Alignment(0, 0),
        content=ft.Text(
            "Inicia sesión para\ncontinuar",
            size=28,
            weight="w800",
            color="#1a1a1a",
            text_align="center"
        )
    )

    # --- 3. Imagen Central (Gatitos) ---
    image_section = ft.Container(
        expand=True, # Ocupa el espacio flexible disponible
        alignment=ft.Alignment(0, 0), # Centrado
        padding=20,
        content=ft.Image(
            src="inicio5.jpg", # <--- Asegúrate de tener esta imagen
            width=300,
            height=250,
            fit="contain",
        )
    )

    # --- 4. Botones Sociales y Email ---

    # Botón Google (Blanco con borde gris sutil y logo)
    btn_google = ft.Container(
        width=325,
        padding=12,
        bgcolor="white",
        border=ft.border.all(1, "#dddddd"),
        border_radius=12,
        on_click=lambda _: print("Google Login"),
        content=ft.Row(
            alignment="center",
            controls=[
                ft.Image(src="https://upload.wikimedia.org/wikipedia/commons/5/53/Google_%22G%22_Logo.svg", width=20, height=20),
                ft.Text("Continua con Google", color="#555555", weight="bold", size=15)
            ]
        )
    )

    # Botón Facebook (Azul oficial)
    btn_facebook = ft.Container(
        width=325,
        padding=12,
        bgcolor="#1877F2",
        border_radius=12,
        on_click=lambda _: print("Facebook Login"),
        content=ft.Row(
            alignment="center",
            controls=[
                ft.Icon(ft.Icons.FACEBOOK, color="white", size=20),
                ft.Text("Continua con Facebook", color="white", weight="bold", size=15)
            ]
        )
    )

    # Botón Email (Azul oscuro de la marca)
    btn_email = ft.Container(
        on_click=lambda _: page.go("/login_email"), # Ruta para "Iniciar sesión con Email"
        width=325,
        padding=15, # Un poco más alto
        bgcolor="#081f37",
        border_radius=12, # Ruta para "Iniciar sesión con Email"
        alignment=ft.Alignment(0, 0),
        content=ft.Text("Iniciar sesión con Email", color="white", weight="bold", size=16)
    )

    # Texto Registro
    text_registro = ft.Row(
        alignment="center",
        controls=[
            ft.Text("¿No tienes cuenta?", color="#666666", size=14),
            ft.TextButton(
                "Regístrate",
                style=ft.ButtonStyle(color="#081f37", padding=0),
                on_click=lambda _: page.go("/registro") # Ruta para Registro
            )
        ]
    )

    # Contenedor de Botones
    buttons_area = ft.Container(
        padding=ft.Padding(25, 0, 25, 30),
        content=ft.Column(
            horizontal_alignment="center",
            spacing=15,
            controls=[
                btn_google,
                btn_facebook,
                ft.Container(height=5), # Espacio extra antes del email
                btn_email,
                text_registro
            ]
        )
    )

    # --- Montaje Final ---
    return ft.View(
        route="/inicio5",
        bgcolor="white",
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    status_bar,
                    title_section,
                    image_section,
                    buttons_area
                ]
            )
        ]
    )