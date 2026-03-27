import flet as ft
from db import get_db_connection
from config.theme import Colores, Estilos, Componentes, Fuentes


def vista_registro_refugio(page: ft.Page):
    """
    Registro de nueva organización/refugio en el sistema.
    Referenciado desde vista_login_refugio como ruta '/registro_refugio'.
    """

    def campo(hint, teclado=ft.KeyboardType.TEXT, es_pass=False):
        return ft.TextField(
            hint_text=hint,
            password=es_pass,
            can_reveal_password=es_pass,
            border_radius=12,
            bgcolor=Colores.INPUT_BG,
            border_width=0,
            text_size=14,
            content_padding=14,
            keyboard_type=teclado,
            text_style=ft.TextStyle(color=Colores.TEXTO_PRIMARIO),
        )

    input_nombre_org  = campo("Nombre de la organización")
    input_email       = campo("Correo institucional", ft.KeyboardType.EMAIL)
    input_num_emp     = campo("Número de empleado / registro", ft.KeyboardType.NUMBER)
    input_pass        = campo("Contraseña", es_pass=True)
    input_pass2       = campo("Confirmar contraseña", es_pass=True)

    texto_error = ft.Text("", color="red", size=12)

    def registrar(e):
        texto_error.value = ""
        nombre_org = input_nombre_org.value.strip()
        email      = input_email.value.strip()
        num_emp    = input_num_emp.value.strip()
        password   = input_pass.value
        password2  = input_pass2.value

        if not nombre_org or not email or not num_emp or not password:
            texto_error.value = "Por favor llena todos los campos."
            page.update()
            return

        if password != password2:
            texto_error.value = "Las contraseñas no coinciden."
            page.update()
            return

        if "@" not in email:
            texto_error.value = "Correo inválido."
            page.update()
            return

        try:
            conn = get_db_connection()
            if not conn:
                raise Exception("Sin conexión a la base de datos")
            cursor = conn.cursor(dictionary=True)

            # Verificar si el correo ya existe
            cursor.execute("SELECT id FROM RefugioUsers WHERE email = %s", (email,))
            if cursor.fetchone():
                texto_error.value = "Este correo ya está registrado."
                page.update()
                cursor.close()
                conn.close()
                return

            # Insertar nuevo refugio
            cursor.execute(
                """INSERT INTO RefugioUsers (nombre_org, email, numero_empleado, password_hash)
                   VALUES (%s, %s, %s, %s)""",
                (nombre_org, email, num_emp, password)
            )

            # Log de alta
            cursor.execute(
                "INSERT INTO Logs (tipo_evento, descripcion, fecha_hora) VALUES (%s, %s, NOW())",
                ("Alta", f"Nuevo refugio registrado: {nombre_org} ({email})")
            )
            conn.commit()
            cursor.close()
            conn.close()

            page.snack_bar = ft.SnackBar(ft.Text("¡Refugio registrado con éxito!"), bgcolor="green")
            page.snack_bar.open = True
            page.go("/login_refugio")

        except Exception as err:
            texto_error.value = f"Error: {err}"
            page.update()

    def etiqueta(texto):
        return ft.Text(texto, style=Estilos.texto_negrita(size=13))

    btn_registrar = ft.Container(
        bgcolor=Colores.PRIMARIO,
        border_radius=14,
        padding=ft.Padding(0, 16, 0, 16),
        alignment=ft.Alignment(0, 0),
        on_click=registrar,
        ink=True,
        shadow=ft.BoxShadow(blur_radius=10, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0, 4)),
        content=ft.Text("Registrar Organización", color="white", weight=ft.FontWeight.BOLD, size=16),
    )

    return ft.View(
        route="/registro_refugio",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Column(
                expand=True,
                spacing=0,
                controls=[
                    Componentes.barra_sistema(color_items=Colores.PRIMARIO),
                    Componentes.header_atras(on_click=lambda _: page.go("/login_refugio")),
                    ft.Container(
                        padding=ft.Padding(24, 10, 24, 40),
                        content=ft.Column(
                            spacing=14,
                            controls=[
                                ft.Text("Registrar Refugio", style=Estilos.titulo_choncho(size=28)),
                                ft.Text(
                                    "Registra tu organización para gestionar mascotas en adopción.",
                                    size=13,
                                    color=Colores.TEXTO_SECUNDARIO,
                                    font_family=Fuentes.REGULAR,
                                ),
                                ft.Container(height=4),
                                etiqueta("Nombre de la organización"),
                                input_nombre_org,
                                etiqueta("Correo institucional"),
                                input_email,
                                etiqueta("Número de empleado / registro"),
                                input_num_emp,
                                etiqueta("Contraseña"),
                                input_pass,
                                etiqueta("Confirmar contraseña"),
                                input_pass2,
                                texto_error,
                                ft.Container(height=8),
                                btn_registrar,
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text("¿Ya tienes cuenta?", color=Colores.GRIS_MEDIO, size=13),
                                        ft.TextButton(
                                            "Iniciar sesión",
                                            style=ft.ButtonStyle(color=Colores.PRIMARIO),
                                            on_click=lambda _: page.go("/login_refugio"),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                ],
            )
        ],
    )
