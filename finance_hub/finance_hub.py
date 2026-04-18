"""Finance Research Hub v2 application entrypoint (Step 1 scaffold)."""

import reflex as rx

from rxconfig import config


class State(rx.State):
    """Initial app state placeholder for Step 1."""


def index() -> rx.Component:
    """Render a dark blank landing page for the Reflex scaffold."""
    return rx.box(
        rx.vstack(
            rx.text("Finance Research Hub", class_name="text-2xl font-semibold"),
            class_name="min-h-screen",
            justify="center",
            align="center",
        ),
        class_name="min-h-screen bg-bg-primary text-text-primary font-sans",
    )


app = rx.App(
    head_components=[
        rx.el.link(
            rel="preconnect",
            href="https://fonts.googleapis.com",
        ),
        rx.el.link(
            rel="preconnect",
            href="https://fonts.gstatic.com",
            crossorigin="",
        ),
        rx.el.link(
            rel="stylesheet",
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap",
        ),
    ],
)
app.add_page(index)
