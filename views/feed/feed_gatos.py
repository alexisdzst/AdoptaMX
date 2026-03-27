import flet as ft
from session_state import set_state
from views.feed.feed import vista_feed


def vista_feed_gatos(page: ft.Page):
    """Feed de Gatos — delega a vista_feed con la categoria 'Gato' pre-seleccionada."""
    set_state(page, "categoria_inicial", "Gato")
    return vista_feed(page)