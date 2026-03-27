from __future__ import annotations

# pyright: reportMissingImports=false

import flet as ft


def main(page: ft.Page) -> None:
    page.title = "DistroMate Flet Sample"
    page.window_width = 520
    page.window_height = 420
    page.padding = 24
    page.theme_mode = ft.ThemeMode.LIGHT

    counter = ft.Text("0", size=44, weight=ft.FontWeight.BOLD)
    subtitle = ft.Text(
        "Package this Flet desktop app with the dm-plugin-flet adapter.",
        size=14,
        color=ft.Colors.BLUE_GREY_700,
    )

    def change(delta: int) -> None:
        counter.value = str(int(counter.value) + delta)
        page.update()

    page.add(
        ft.Column(
            expand=True,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("DistroMate Flet Sample", size=28, weight=ft.FontWeight.W_600),
                subtitle,
                counter,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.FilledTonalButton("-1", on_click=lambda _: change(-1)),
                        ft.FilledButton("+1", on_click=lambda _: change(1)),
                    ],
                ),
            ],
        )
    )


if __name__ == "__main__":
    ft.app(target=main)
