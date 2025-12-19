import flet as ft
import datetime


def main(page: ft.Page):
    page.title = "Hello World App"
    page.window.width = 360
    page.theme_mode = "dark"

    page.add(ft.Text("🏕️ Hello, World!", size=30, color=ft.Colors.WHITE))
    page.add(ft.Divider())
    page.add(ft.Text("Hello from Sami. Have a great day!"))
    page.add(ft.Text("This is my first flet learning app. It's 3:30 AM here. I have introduced to a new framework and I am loving it so far!"))

    # Setting footer text with the current year
    
    current_year = datetime.datetime.now().year
    footer_text = ft.Text(f"© {current_year} Sami. All rights reserved.", size=12, color=ft.Colors.GREY)
    page.add(ft.Divider())
    page.add(footer_text)
    page.add(ft.Text("Made with ❤️ using Flet", size=12, color=ft.Colors.GREY))













ft.app(target=main)