import flet as ft
from config.theme import Colores, Estilos, Componentes, Fuentes
from services.mascotas_service import MascotasService
from services.solicitudes_service import SolicitudesService
from session_state import get_state, remove_state


def vista_detalle_mascota(page: ft.Page):
    """
    CU-03: Ver Detalle Mascota
    CU-04: Solicitar Adopción (formulario emergente con validación)
    """

    # Recuperar el ID de mascota guardado en sesión por el feed
    pet_id = get_state(page, "mascota_id")
    mascota = None

    if pet_id:
        mascota = MascotasService.obtener_mascota_por_id(pet_id)

    # Fallback si no hay datos
    if not mascota:
        mascota = {
            "pet_id": 0,
            "nombre": "Mascota",
            "especie": "—",
            "raza": "—",
            "genero": "—",
            "edad_anios": 0,
            "tamanio": "—",
            "descripcion": "No se pudo cargar la información.",
            "main_image_url": "",
            "estatus": "Disponible",
        }

    # ── MODAL DE SOLICITUD DE ADOPCIÓN (CU-04) ──────────────────────────────

    input_nombre_sol = ft.TextField(
        hint_text="Tu nombre completo",
        border_radius=10,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        text_size=14,
        content_padding=12,
    )
    input_tel_sol = ft.TextField(
        hint_text="Tu teléfono",
        border_radius=10,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        keyboard_type=ft.KeyboardType.PHONE,
        text_size=14,
        content_padding=12,
    )
    input_correo_sol = ft.TextField(
        hint_text="Tu correo electrónico",
        border_radius=10,
        bgcolor=Colores.INPUT_BG,
        border_width=0,
        keyboard_type=ft.KeyboardType.EMAIL,
        text_size=14,
        content_padding=12,
    )
    texto_estado_modal = ft.Text("", color="red", size=12)

    def cerrar_modal(e=None):
        dialogo.open = False
        page.update()

    def enviar_solicitud(e):
        nombre_v = input_nombre_sol.value.strip()
        tel_v = input_tel_sol.value.strip()
        correo_v = input_correo_sol.value.strip()

        # Validación: campos vacíos (CU-04, paso 5)
        if not nombre_v or not tel_v or not correo_v:
            texto_estado_modal.value = "Por favor, llena todos los campos."
            page.update()
            return

        # Validación: formato de correo (CU-04, paso 5 / Excepción E1)
        if "@" not in correo_v or "." not in correo_v.split("@")[-1]:
            texto_estado_modal.value = "El correo no tiene un formato válido."
            input_correo_sol.error_text = "Correo inválido"
            page.update()
            return
        else:
            input_correo_sol.error_text = None

        # Llamar al servicio (CU-04, pasos 6 y 7)
        exito, mensaje = SolicitudesService.crear_solicitud(
            nombre_completo=nombre_v,
            telefono=tel_v,
            correo=correo_v,
            pet_id=mascota["pet_id"],
        )

        cerrar_modal()

        # Feedback al usuario
        color_snack = "green" if exito else "red"
        page.snack_bar = ft.SnackBar(ft.Text(mensaje), bgcolor=color_snack)
        page.snack_bar.open = True
        page.update()

    dialogo = ft.AlertDialog(
        modal=True,
        title=ft.Text(
            f"Adoptar a {mascota['nombre']}",
            style=Estilos.subtitulo_bold(size=18),
        ),
        content=ft.Column(
            tight=True,
            spacing=12,
            controls=[
                ft.Text(
                    "Déjanos tus datos y nos pondremos en contacto contigo.",
                    size=13,
                    color=Colores.TEXTO_SECUNDARIO,
                    font_family=Fuentes.REGULAR,
                ),
                ft.Text("Nombre completo", style=Estilos.texto_negrita(size=13)),
                input_nombre_sol,
                ft.Text("Teléfono", style=Estilos.texto_negrita(size=13)),
                input_tel_sol,
                ft.Text("Correo electrónico", style=Estilos.texto_negrita(size=13)),
                input_correo_sol,
                texto_estado_modal,
            ],
        ),
        actions=[
            ft.TextButton(
                "Cancelar",
                style=ft.ButtonStyle(color=Colores.GRIS_MEDIO),
                on_click=cerrar_modal,
            ),
            ft.Container(
                bgcolor=Colores.PRIMARIO,
                border_radius=10,
                padding=ft.Padding(16, 8, 16, 8),
                on_click=enviar_solicitud,
                content=ft.Text(
                    "Enviar Solicitud",
                    color="white",
                    weight=ft.FontWeight.BOLD,
                    size=14,
                ),
            ),
        ],
        actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    def abrir_modal(e):
        # Si es invitado, mostrar aviso y redirigir al login
        if get_state(page, "modo_invitado"):
            dlg_invitado = ft.AlertDialog(
                modal=True,
                title=ft.Text("Crea una cuenta gratis", style=Estilos.subtitulo_bold(size=18)),
                content=ft.Text(
                    "Para solicitar la adopción necesitas iniciar sesión o registrarte. ¡Es rápido y gratuito!",
                    size=13,
                    color=Colores.TEXTO_SECUNDARIO,
                    font_family=Fuentes.REGULAR,
                ),
                actions=[
                    ft.TextButton(
                        "Cancelar",
                        style=ft.ButtonStyle(color=Colores.GRIS_MEDIO),
                        on_click=lambda _: _cerrar_aviso(dlg_invitado),
                    ),
                    ft.Container(
                        bgcolor=Colores.PRIMARIO,
                        border_radius=10,
                        padding=ft.Padding(16, 8, 16, 8),
                        on_click=lambda _: _ir_registro(dlg_invitado),
                        content=ft.Text("Registrarme", color="white",
                                        weight=ft.FontWeight.BOLD, size=14),
                    ),
                ],
                actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            )
            page.dialog = dlg_invitado
            dlg_invitado.open = True
            page.update()
            return

        # Limpiar campos antes de abrir
        input_nombre_sol.value = ""
        input_tel_sol.value = ""
        input_correo_sol.value = ""
        texto_estado_modal.value = ""
        dialogo.open = True
        page.dialog = dialogo
        page.update()

    def _cerrar_aviso(dlg):
        dlg.open = False
        page.update()

    def _ir_registro(dlg):
        dlg.open = False
        remove_state(page, "modo_invitado")
        page.go("/registro")
        page.update()

    # ── SECCIÓN DE IMAGEN ────────────────────────────────────────────────────

    img_src = mascota.get("main_image_url") or "assets/placeholder.png"
    seccion_imagen = ft.Stack(
        controls=[
            ft.Image(
                src=img_src,
                width=375,
                height=280,
                fit="cover",
            ),
            # Botón atrás encima de la imagen
            ft.Container(
                top=40,
                left=15,
                content=ft.IconButton(
                    icon=ft.Icons.ARROW_BACK_IOS,
                    icon_color="white",
                    icon_size=22,
                    bgcolor="#44000000",
                    on_click=lambda _: page.go("/feed"),
                ),
            ),
        ]
    )

    # ── BADGE DE ESTADO ──────────────────────────────────────────────────────

    estatus = mascota.get("estatus", "Disponible")
    color_badge = "#2ecc71" if estatus == "Disponible" else "#e74c3c"
    badge_estatus = ft.Container(
        bgcolor=color_badge,
        border_radius=20,
        padding=ft.Padding(10, 4, 10, 4),
        content=ft.Text(estatus, color="white", size=12, weight=ft.FontWeight.BOLD),
    )

    # ── CHIPS DE CARACTERÍSTICAS ─────────────────────────────────────────────

    def chip_info(icono, texto):
        return ft.Container(
            bgcolor=Colores.GRIS_CLARO,
            border_radius=20,
            padding=ft.Padding(10, 6, 10, 6),
            content=ft.Row(
                spacing=6,
                tight=True,
                controls=[
                    ft.Icon(icono, size=14, color=Colores.PRIMARIO),
                    ft.Text(texto, size=12, font_family=Fuentes.REGULAR, color=Colores.TEXTO_PRIMARIO),
                ],
            ),
        )

    tamanio_label = {"P": "Pequeño", "M": "Mediano", "G": "Grande"}.get(
        mascota.get("tamanio", ""), mascota.get("tamanio", "—")
    )

    chips = ft.Row(
        wrap=True,
        spacing=8,
        run_spacing=8,
        controls=[
            chip_info(ft.Icons.CAKE_OUTLINED, f"{mascota.get('edad_anios', '?')} años"),
            chip_info(ft.Icons.STRAIGHTEN, tamanio_label),
            chip_info(
                ft.Icons.MALE if mascota.get("genero") == "M" else ft.Icons.FEMALE,
                "Macho" if mascota.get("genero") == "M" else "Hembra",
            ),
            chip_info(ft.Icons.PETS, mascota.get("especie", "—")),
        ],
    )

    # ── NIVELES (Socialización e Independencia) ──────────────────────────────

    def barra_nivel(etiqueta, valor):
        """Barra de progreso para nivel de 1 a 5."""
        nivel = int(valor or 0)
        return ft.Column(
            spacing=4,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(etiqueta, size=13, font_family=Fuentes.REGULAR, color=Colores.TEXTO_SECUNDARIO),
                        ft.Text(f"{nivel}/5", size=13, font_family=Fuentes.NEGRILLA, color=Colores.PRIMARIO),
                    ],
                ),
                ft.ProgressBar(
                    value=nivel / 5,
                    bgcolor=Colores.GRIS_CLARO,
                    color=Colores.PRIMARIO,
                    height=6,
                    border_radius=10,
                ),
            ],
        )

    seccion_niveles = ft.Column(
        spacing=12,
        controls=[
            ft.Text("Personalidad", style=Estilos.subtitulo_bold(size=16)),
            barra_nivel("Socialización", mascota.get("nivel_socializacion", 0)),
            barra_nivel("Independencia", mascota.get("nivel_independencia", 0)),
        ],
    )

    # ── BOTÓN PRINCIPAL DE ADOPCIÓN ──────────────────────────────────────────

    btn_adoptar = ft.Container(
        bgcolor=Colores.PRIMARIO if estatus == "Disponible" else Colores.GRIS_MEDIO,
        border_radius=14,
        padding=ft.Padding(0, 16, 0, 16),
        alignment=ft.Alignment(0, 0),
        shadow=ft.BoxShadow(blur_radius=12, color=Colores.SOMBRA_ACTIVA, offset=ft.Offset(0, 4)),
        on_click=abrir_modal if estatus == "Disponible" else None,
        ink=estatus == "Disponible",
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
            controls=[
                ft.Icon(ft.Icons.FAVORITE_BORDER, color="white", size=20),
                ft.Text(
                    "Solicitar Adopción" if estatus == "Disponible" else "No Disponible",
                    color="white",
                    weight=ft.FontWeight.BOLD,
                    size=16,
                ),
            ],
        ),
    )

    # ── ENSAMBLADO FINAL ─────────────────────────────────────────────────────

    contenido_scroll = ft.Column(
        spacing=0,
        controls=[
            # Imagen con botón atrás encima
            seccion_imagen,

            # Tarjeta blanca con toda la info
            ft.Container(
                bgcolor=Colores.FONDO,
                border_radius=ft.BorderRadius(top_left=24, top_right=24, bottom_left=0, bottom_right=0),
                padding=ft.Padding(24, 24, 24, 30),
                content=ft.Column(
                    spacing=20,
                    controls=[
                        # Nombre + badge
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    mascota.get("nombre", ""),
                                    style=Estilos.titulo_choncho(size=26),
                                ),
                                badge_estatus,
                            ],
                        ),
                        ft.Text(
                            mascota.get("raza", ""),
                            size=14,
                            color=Colores.TEXTO_SECUNDARIO,
                            font_family=Fuentes.REGULAR,
                        ),
                        # Chips de características
                        chips,
                        ft.Divider(height=1, color=Colores.GRIS_CLARO),
                        # Descripción
                        ft.Text("Sobre mí", style=Estilos.subtitulo_bold(size=16)),
                        ft.Text(
                            mascota.get("descripcion", "Sin descripción disponible."),
                            size=14,
                            color=Colores.TEXTO_SECUNDARIO,
                            font_family=Fuentes.REGULAR,
                        ),
                        ft.Divider(height=1, color=Colores.GRIS_CLARO),
                        # Niveles
                        seccion_niveles,
                        ft.Container(height=8),
                        # Botón adoptar
                        btn_adoptar,
                    ],
                ),
            ),
        ],
    )

    return ft.View(
        route="/detalle",
        bgcolor=Colores.FONDO_PANTALLA,
        padding=0,
        scroll=ft.ScrollMode.AUTO,
        controls=[contenido_scroll],
    )