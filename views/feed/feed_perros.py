import flet as ft
from session_state import set_state
from views.feed.feed import vista_feed


def vista_feed_perros(page: ft.Page):
    """Feed de Perros — delega a vista_feed con la categoria 'Perro' pre-seleccionada."""
    set_state(page, "categoria_inicial", "Perro")
    return vista_feed(page)