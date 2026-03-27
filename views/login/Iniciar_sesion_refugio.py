import flet as ft
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes, Fuentes

def vista_login_refugio(page: ft.Page):

    # --- LÓGICA DE VALIDACIÓN ---
    def validar_datos(e):
        email_val = input_email.value
        empleado_val = input_empleado.value # <--- Nuevo valor
        pass_val = input_pass.value

        # Validar que no estén vacíos
        if not email_val or not empleado_val or not pass_val:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor llena todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            # Buscamos en la tabla de Refugios o Empleados
            # NOTA: Ajusta el nombre de tu tabla (ej: 'Staff', 'RefugioUsers') y columnas
            sql = """
                SELECT * FROM RefugioUsers
                WHERE email = %s
                AND numero_empleado = %s
                AND password_hash = %s
            """
            val = (email_val, empleado_val, pass_val)

            cursor.execute(sql, val)
            usuario = cursor.fetchone()

            cursor.close()
            connection.close()

            if usuario:
                print(f"Bienvenido Staff: {usuario.get('nombre', 'Usuario')}")
                page.go("/exito") # O redirigir a panel de refugio
            else:
                page.snack_bar = ft.SnackBar(ft.Text("Credenciales incorrectas"), bgcolor="red")
                page.snack_bar.open = True
                page.update()

        except Exception as error:
            print(f"Error Database: {error}")
            page.snack_bar = ft.SnackBar(ft.Text("Error de conexión"), bgcolor="red")
            page.snack_bar.open = True
            page.update()


    # --- ELEMENTOS DE LA UI (Usando Theme) ---

    # 1. Título
    titulo_seccion = ft.Column(
        spacing=5,
        controls=[
             ft.Text("Acceso Refugio", style=Estilos.titulo_choncho(size=28)),
             ft.Text("Ingresa tus credenciales de staff", style=Estilos.subtitulo(size=14))
        ]
    )

    # 2. Inputs

    # Campo Email
    label_email = ft.Text("Correo Institucional", style=Estilos.texto_negrita(size=14))
    input_email = ft.TextField(
        hint_text="ejemplo@refugio.com",
        border_radius=12,
        bgcolor=Colores.GRIS_CLARO, # Usamos variables del theme
        border_width=0,
        text_size=15,
        content_padding=15,
        text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO)
    )

    # Campo Número de Empleado (NUEVO)
    label_empleado = ft.Text("Número de Empleado", style=Estilos.texto_negrita(size=14))
    input_empleado = ft.TextField(
        hint_text="Ej. EMP-001",
        border_radius=12,
        bgcolor=Colores.GRIS_CLARO,
        border_width=0,
        text_size=15,
        content_padding=15,
        keyboard_type=ft.KeyboardType.NUMBER, # Teclado numérico sugerido
        text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO)
    )

    # Campo Contraseña
    label_pass = ft.Text("Contraseña", style=Estilos.texto_negrita(size=14))
    input_pass = ft.TextField(
        hint_text="Ingresa tu contraseña",
        password=True,
        can_reveal_password=True,
        border_radius=12,
        bgcolor=Colores.GRIS_CLARO,
        border_width=0,
        text_size=15,
        content_padding=15,
        text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO)
    )

    # Botón Entrar
    btn_login = ft.Container(
        width=float("inf"), # Ocupa todo el ancho disponible
        height=50,
        bgcolor=Colores.PRIMARIO,
        border_radius=12,
        alignment=ft.Alignment(0, 0),
        on_click=validar_datos,
        content=ft.Text("Iniciar Sesión", color=Colores.FONDO_PANTALLA, weight=ft.FontWeight.BOLD, size=16),
        shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0,5))
    )

    # Link Registro Refugio
    register_text = ft.Column(
        alignment=ft.MainAxisAlignment.CENTER,        # Centrado vertical
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, # Centrado horizontal
        spacing=0, # Poco espacio entre el texto y el botón
        controls=[
            ft.Text("¿Tu refugio no está registrado?", color=Colores.GRIS_MEDIO),
            ft.TextButton(
                "Registrar Organización",
                style=ft.ButtonStyle(color=Colores.PRIMARIO),
                # Asegúrate que esta ruta exista en tu router
                on_click=lambda _: page.go("/registro_refugio")
            )
        ]
    )

    # --- ENSAMBLADO DE LA VISTA ---
    return ft.View(
        route="/login_refugio",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    # 1. Barra superior
                    Componentes.barra_sistema(Colores.PRIMARIO),

                    # 2. Header con botón atrás
                    Componentes.header_atras(on_click=lambda _: page.go("/opciones")),

                    # 3. Contenido del formulario con Scroll
                    ft.Container(
                        padding=ft.Padding(30, 0, 30, 30),
                        expand=True, # Para que ocupe el espacio y permita scroll si es necesario
                        content=ft.Column(
                            scroll=ft.ScrollMode.AUTO, # Scroll por si el teclado tapa campos
                            spacing=15,
                            controls=[
                                titulo_seccion,
                                ft.Container(height=20), # Espaciador

                                label_email,
                                input_email,

                                label_empleado, # <--- Aquí va el nuevo campo
                                input_empleado,

                                label_pass,
                                input_pass,

                                ft.Container(height=10),
                                btn_login,

                                ft.Container(height=10),
                                register_text
                            ]
                        )
                    )
                ]
            )
        ]
    )