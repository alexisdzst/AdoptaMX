import flet as ft
from session_state import set_state
from views.feed.feed import vista_feed


def vista_feed_otros(page: ft.Page):
    """Feed de Otros — delega a vista_feed con la categoria 'Otros' pre-seleccionada."""
    set_state(page, "categoria_inicial", "Otros")
    return vista_feed(page)