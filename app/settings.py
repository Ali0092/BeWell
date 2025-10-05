import flet as ft

def main(page: ft.Page):
    page.title = "Menu & Theme Switch Example"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Function to handle radio change
    def theme_changed(e):
        if theme_radio.value == "dark":
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    # SETTINGS SCREEN
    theme_radio = ft.RadioGroup(
        content=ft.Row(
            [
                ft.Text("Enable Dark Theme"),
                ft.Radio(value="dark", label="", fill_color=ft.colors.BLUE),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        ),
        value="light",  # Default theme
        on_change=theme_changed,
    )

    settings_view = ft.View(
        "/settings",
        [
            ft.AppBar(
                title=ft.Text("Settings"),
                leading=ft.IconButton(ft.icons.ARROW_BACK, on_click=lambda _: page.go("/")),
            ),
            ft.Container(
                content=theme_radio,
                padding=20,
            ),
        ],
    )

    # HOME SCREEN
    def open_settings(e):
        page.go("/settings")

    home_view = ft.View(
        "/",
        [
            ft.AppBar(
                title=ft.Text("My App"),
                actions=[ft.IconButton(ft.icons.MENU, on_click=open_settings)],
            ),
            ft.Container(
                content=ft.Text("Welcome! Use the menu to open settings.", size=18),
                alignment=ft.alignment.center,
                expand=True
            ),
        ],
    )

    # ROUTING
    def route_change(route):
        page.views.clear()
        if page.route == "/settings":
            page.views.append(settings_view)
        else:
            page.views.append(home_view)
        page.update()

    def view_pop(view):
        page.views.pop()
        page.go(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)

ft.app(target=main)
