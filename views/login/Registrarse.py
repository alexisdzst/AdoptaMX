import flet as ft
from db import get_db_connection

def vista_registro(page: ft.Page):

    # --- LÓGICA DE REGISTRO (Basada en tu PHP) ---
    def registrar_usuario(e):
        nombre = input_nombre.value
        paterno = input_paterno.value
        email = input_email.value
        password = input_pass.value

        # 1. Validación visual (campos vacíos)
        if not nombre or not paterno or not email or not password:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor, llena todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        try:
            connection = get_db_connection()
            if connection is None:
                raise Exception("No se pudo conectar a la base de datos")

            cursor = connection.cursor()

            # --- PASO 1: VERIFICAR CORREO (Igual que tu PHP) ---
            # PHP: SELECT user_id FROM Users WHERE email = ?
            sql_check = "SELECT user_id FROM Users WHERE email = %s"
            cursor.execute(sql_check, (email,))
            existe = cursor.fetchone()

            if existe:
                # El correo ya existe
                page.snack_bar = ft.SnackBar(ft.Text("Este correo ya está registrado."), bgcolor="orange")
                page.snack_bar.open = True
                page.update()
                cursor.close()
                connection.close()
                return # Detenemos aquí

            # --- PASO 2: INSERTAR USUARIO (Igual que tu PHP) ---
            # PHP: INSERT INTO Users ... VALUES (?, ?, ?, ?)
            # Nota: Usamos 'password_hash' para guardar la contraseña (aunque sea texto plano por ahora)
            sql_insert = "INSERT INTO Users (nombre, paterno, email, password_hash) VALUES (%s, %s, %s, %s)"
            val_insert = (nombre, paterno, email, password)

            cursor.execute(sql_insert, val_insert)
            connection.commit() # Guardar cambios
            page.go("/exito") # Redirigir a pantalla de éxito

            cursor.close()
            connection.close()

            print("¡Cuenta creada con éxito!")
            page.snack_bar = ft.SnackBar(ft.Text("¡Registro exitoso!"), bgcolor="green")
            page.snack_bar.open = True
            page.update()

            # Redirigir al Login para que inicie sesión
            page.go("/login_email")

        except Exception as error:
            print(f"Error MySQL: {error}")
            page.snack_bar = ft.SnackBar(ft.Text(f"Error: {error}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()


    # --- ELEMENTOS DE LA INTERFAZ ---

    # 1. Barra de Estado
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

    # 2. Header
    header = ft.Container(
        padding=ft.Padding(25, 10, 25, 20),
        alignment=ft.Alignment(0, 0),
        content=ft.Text(
            spans=[
                ft.TextSpan("Adopta", ft.TextStyle(size=24, weight="w900", color="#081f37")),
                ft.TextSpan("MX", ft.TextStyle(size=24, weight="w900", color="#ffb700")),
            ]
        )
    )

    # 3. Formulario
    title = ft.Text("Crear cuenta", size=28, weight="w900", color="#1a1a1a")

    # Inputs
    def crear_input(hint, es_password=False):
        return ft.TextField(
            hint_text=hint,
            password=es_password,
            can_reveal_password=es_password,
            border_radius=12,
            bgcolor="#f5f5f5",
            border_width=0,
            text_size=15,
            content_padding=15
        )

    lbl_nombre = ft.Text("Nombre", weight="bold", size=14, color="#333")
    input_nombre = crear_input("Ingresa tu nombre")

    lbl_paterno = ft.Text("Apellido Paterno", weight="bold", size=14, color="#333")
    input_paterno = crear_input("Ingresa tu apellido paterno")

    lbl_email = ft.Text("Correo electrónico", weight="bold", size=14, color="#333")
    input_email = crear_input("Ingresa tu correo")

    lbl_pass = ft.Text("Contraseña", weight="bold", size=14, color="#333")
    input_pass = crear_input("Crea una contraseña", es_password=True)

    # Botón Registrarse (Con margen superior)
    btn_registrar = ft.Container(
        width=325,
        padding=15,
        bgcolor="#081f37",
        border_radius=12,
        margin=ft.margin.only(top=30), # Separación del botón
        alignment=ft.Alignment(0, 0),
        on_click=registrar_usuario, # Conectado a la lógica
        content=ft.Text("Registrarse", color="white", weight="bold", size=16)
    )

    # Link Login
    login_link = ft.Row(
        alignment="center",
        controls=[
            ft.Text("¿Ya tienes cuenta?", color="#666666"),
            ft.TextButton(
                "Inicia sesión",
                style=ft.ButtonStyle(color="#081f37"),
                on_click=lambda _: page.go("/login_email")
            )
        ]
    )

    # Contenedor Principal
    form_container = ft.Container(
        padding=30,
        content=ft.Column(
            spacing=10,
            controls=[
                title,
                ft.Container(height=10),
                lbl_nombre, input_nombre,
                lbl_paterno, input_paterno,
                lbl_email, input_email,
                lbl_pass, input_pass,
                btn_registrar,
                ft.Container(height=10),
                login_link
            ]
        )
    )

    # Indicador Home
    home_indicator = ft.Container(
        alignment=ft.Alignment(0, 1),
        height=20,
        padding=ft.Padding(0, 0, 0, 8),
        content=ft.Container(width=135, height=5, bgcolor="black", border_radius=10)
    )

    return ft.View(
        route="/registro",
        bgcolor="white",
        padding=0,
        scroll="auto",
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    status_bar,
                    header,
                    form_container,
                    ft.Container(expand=True),
                    home_indicator
                ]
            )
        ]
    )