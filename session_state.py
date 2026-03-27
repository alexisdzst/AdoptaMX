"""
session_state.py
----------------
Reemplazo compatible de page.session para versiones nuevas de Flet
donde 'Session' ya no expone .set() / .get() / .remove().

Uso:
    from session_state import set_state, get_state, remove_state

    set_state(page, "modo_invitado", True)
    get_state(page, "modo_invitado")          # devuelve True o None
    remove_state(page, "modo_invitado")
"""


def _store(page):
    """Devuelve el dict de estado adjunto al objeto page (lo crea si no existe)."""
    if not hasattr(page, "_app_state"):
        page._app_state = {}
    return page._app_state


def set_state(page, key: str, value):
    _store(page)[key] = value


def get_state(page, key: str, default=None):
    return _store(page).get(key, default)


def remove_state(page, key: str):
    _store(page).pop(key, None)