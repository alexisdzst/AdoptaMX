import flet as ft
from db import get_db_connection

def vista_login_email(page: ft.Page):

    def validar_datos(e):
        email_val = input_email.value
        pass_val = input_pass.value

        try:
            connection = get_db_connection()
            # dictionary=True es vital para poder decir usuario['nombre']
            cursor = connection.cursor(dictionary=True)

            # --- CAMBIOS AQUÍ ---
            # Buscamos coincidencias con TUS columnas exactas
            sql = "SELECT * FROM Users WHERE email = %s AND password_hash = %s"
            val = (email_val, pass_val)

            cursor.execute(sql, val)
            usuario = cursor.fetchone()

            cursor.close()
            connection.close()

            if usuario:
                print(f"Bienvenido {usuario['nombre']} (ID: {usuario['user_id']})")
                page.go("/exito")
            else:
                page.snack_bar = ft.SnackBar(ft.Text("Correo o contraseña incorrectos"), bgcolor="red")
                page.snack_bar.open = True
                page.update()

        except Exception as error:
            print(f"Error MySQL: {error}")
            page.snack_bar = ft.SnackBar(ft.Text("Error al conectar con la base de datos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    # ... (COPIAR EL RESTO DEL DISEÑO VISUAL QUE YA TE PASÉ ANTES) ...
    # (El diseño no cambia, solo la función validar_datos de arriba)

    # --- 1. Barra de Estado ---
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

    # --- 2. Header (AdoptaMX) ---
    header = ft.Container(
        padding=ft.Padding(25, 10, 25, 20),
        alignment=ft.Alignment(0, 0), # Centro
        content=ft.Text(
            spans=[
                ft.TextSpan("Adopta", ft.TextStyle(size=30, weight="w900", color="#081f37")),
                ft.TextSpan("MX", ft.TextStyle(size=30, weight="w900", color="#ffb700")),
            ]
        )
    )

    # --- 3. Formulario ---

    # Título
    title = ft.Text("Iniciar sesión", size=28, weight="w900", color="#1a1a1a")

    # Input Email
    label_email = ft.Text("Correo electrónico", size=14, weight="bold", color="#333")
    input_email = ft.TextField(
        hint_text="Ingresa tu correo",
        border_radius=12,
        bgcolor="#f5f5f5", # Gris muy clarito
        border_width=0,    # Sin borde negro
        text_size=15,
        content_padding=15
    )

    # Input Password
    label_pass = ft.Text("Contraseña", size=14, weight="bold", color="#333")
    input_pass = ft.TextField(
        hint_text="Ingresa tu contraseña",
        password=True,
        can_reveal_password=True,
        border_radius=12,
        bgcolor="#f5f5f5",
        border_width=0,
        text_size=15,
        content_padding=15
    )

    # Olvidaste contraseña
    forgot_pass = ft.Container(
        alignment=ft.Alignment(1, 0), # Alineado a la derecha
        content=ft.TextButton(
            "¿Olvidaste tu contraseña?",
            style=ft.ButtonStyle(color="#666666")
        )
    )

    # Botón Entrar
    btn_login = ft.Container(
        width=325,
        padding=15,
        bgcolor="#081f37", # Azul oscuro
        border_radius=12,
        alignment=ft.Alignment(0, 0),
        on_click=validar_datos, # <--- Aquí conectamos la lógica
        content=ft.Text("Entrar", color="white", weight="bold", size=16)
    )

    # Registro
    register_text = ft.Row(
        alignment="center",
        controls=[
            ft.Text("¿No tienes cuenta?", color="#666666"),
            ft.TextButton(
                "Regístrate",
                style=ft.ButtonStyle(color="#081f37"),
                on_click=lambda _: page.go("/registro")
            )
        ]
    )

    # Contenedor del Formulario
    form_container = ft.Container(
        padding=30,
        content=ft.Column(
            spacing=15,
            controls=[
                title,
                ft.Container(height=10), # Espacio
                label_email,
                input_email,
                ft.Container(height=5),
                label_pass,
                input_pass,
                forgot_pass,
                ft.Container(height=10),
                btn_login,
                ft.Container(height=10),
                register_text
            ]
        )
    )

    # --- Home Indicator ---
    home_indicator = ft.Container(
        alignment=ft.Alignment(0, 1),
        height=20,
        padding=ft.Padding(0, 0, 0, 8),
        content=ft.Container(width=135, height=5, bgcolor="black", border_radius=10)
    )

    return ft.View(
        route="/login_email",
        bgcolor="white",
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    status_bar,
                    header,
                    form_container,
                    ft.Container(expand=True), # Empuja el indicador al final
                    home_indicator
                ]
            )
        ]
    )