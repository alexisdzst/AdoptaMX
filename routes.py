import flet as ft

# --- Pantallas de Onboarding ---
from views.inicio.pantalla_splash import vista_splash
from views.inicio.pantalla_inicio_1 import vista_inicio1
from views.inicio.pantalla_inicio_2 import vista_inicio2
from views.inicio.pantalla_inicio_3 import vista_inicio3
from views.inicio.pantalla_inicio_4 import vista_inicio4
from views.inicio.pantalla_inicio_5 import vista_inicio5
from views.inicio.opciones import vista_opciones_ingreso

# --- Login / Registro Adoptante ---
from views.login.Iniciar_sesion import vista_login_email
from views.login.Registrarse import vista_registro
from views.login.pantalla_exito import vista_exito

# --- Login / Registro Refugio ---
from views.login.Iniciar_sesion_refugio import vista_login_refugio
from views.login.refugio import vista_registro_refugio

# --- Feed público ---
from views.feed.feed import vista_feed
from views.feed.feed_perros import vista_feed_perros
from views.feed.feed_gatos import vista_feed_gatos
from views.feed.feed_otros import vista_feed_otros

# --- Detalle + Solicitud de Adopción (CU-03, CU-04) ---
from views.detalle.detalle_mascota import vista_detalle_mascota

# --- Panel Admin Refugio (CU-06, CU-07) ---
from views.panel.panel_refugio import vista_panel_refugio
from views.panel.publicar_mascota import vista_publicar_mascota


class Router:
    def __init__(self, page: ft.Page):
        self.page = page

        self.routes = {
            # Splash
            "/": vista_splash,

            # Onboarding
            "/inicio1": vista_inicio1,
            "/inicio2": vista_inicio2,
            "/inicio3": vista_inicio3,
            "/inicio4": vista_inicio4,
            "/inicio5": vista_inicio5,
            "/opciones": vista_opciones_ingreso,

            # Auth — Adoptante
            "/login_email": vista_login_email,
            "/registro":    vista_registro,
            "/exito":       vista_exito,

            # Auth — Refugio
            "/login_refugio":    vista_login_refugio,
            "/registro_refugio": vista_registro_refugio,

            # Feed público (CU-01, CU-02)
            "/feed":        vista_feed,
            "/feed_perros": vista_feed_perros,
            "/feed_gatos":  vista_feed_gatos,
            "/feed_otros":  vista_feed_otros,

            # Detalle + Adopción (CU-03, CU-04)
            "/detalle": vista_detalle_mascota,

            # Panel admin refugio (CU-06, CU-07)
            "/panel_refugio":    vista_panel_refugio,
            "/publicar_mascota": vista_publicar_mascota,
        }

    def route_change(self, route):
        self.page.views.clear()

        vista_funcion = self.routes.get(self.page.route)

        if vista_funcion:
            try:
                nueva_vista = vista_funcion(self.page)
                self.page.views.append(nueva_vista)
                print(f"[Router] → {self.page.route}")
            except Exception as e:
                import traceback
                print(f"[Router] ERROR en '{self.page.route}': {e}")
                traceback.print_exc()
        else:
            print(f"[Router] Ruta no encontrada: {self.page.route}")
            self.page.go("/inicio1")

        self.page.update()

    def view_pop(self, view):
        self.page.views.pop()
        if self.page.views:
            top_view = self.page.views[-1]
            self.page.go(top_view.route)
