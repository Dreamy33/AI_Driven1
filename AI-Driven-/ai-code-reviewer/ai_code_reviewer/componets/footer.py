import reflex as rx


TEXT_MUTED = "#475569"
BORDER = "#cbd5e1"
BG_SOFT = "#f8fafc"


def footer():
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.link("About", href="/about", color=TEXT_MUTED),
                rx.link("GitHub", href="https://github.com", color=TEXT_MUTED),
                rx.link("Contact", href="mailto:support@example.com", color=TEXT_MUTED),
                spacing="6",
            ),
            rx.text("Built with Reflex", size="2", color=TEXT_MUTED),
            rx.text("© 2026 AI Code Reviewer", size="2", color=TEXT_MUTED),
            spacing="2",
            align="center",
        ),
        border_top=f"1px solid {BORDER}",
        margin_top="2.5em",
        padding="1.4em 1em 2em 1em",
        bg=BG_SOFT,
    )