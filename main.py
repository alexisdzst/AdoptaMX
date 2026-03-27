import flet as ft
import asyncio
from config.theme import aplicar_configuracion_global, Colores
from routes import Router

def main(page: ft.Page):
    aplicar_configuracion_global(page)
    router = Router(page)
    page.on_route_change = router.route_change
    page.on_view_pop = router.view_pop
    page.go("/inicio1")   # Va directo al inicio (sin splash async)

if __name__ == "__main__":
    ft.app(main, assets_dir="assets")  # ft.app en lugar de ft.run