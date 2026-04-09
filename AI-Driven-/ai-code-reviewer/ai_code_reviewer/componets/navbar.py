import reflex as rx


ACCENT = "#0e7490"
ACCENT_DARK = "#155e75"
TEXT_MAIN = "#0f172a"
TEXT_MUTED = "#475569"
BORDER = "#cbd5e1"


def nav_link(label: str, href: str) -> rx.Component:
    return rx.link(
        label,
        href=href,
        color=TEXT_MUTED,
        weight="medium",
        padding="0.45em 0.8em",
        border_radius="999px",
        transition="all 160ms ease",
        _hover={
            "color": ACCENT_DARK,
            "bg": "#e2f3f7",
            "text_decoration": "none",
        },
    )


def navbar():
    return rx.box(
        rx.hstack(
            rx.hstack(
                rx.box(
                    rx.icon("shield_check", size=22, color="white"),
                    bg="linear-gradient(135deg, #0e7490 0%, #155e75 100%)",
                    padding="0.45em",
                    border_radius="0.5em",
                    box_shadow="0 6px 16px rgba(14, 116, 144, 0.35)",
                ),
                rx.heading("AI Code Reviewer", size="5", color=TEXT_MAIN, font_family="Space Grotesk, ui-sans-serif"),
                spacing="3",
                align="center",
            ),
            rx.spacer(),
            rx.hstack(
                nav_link("Home", "/"),
                nav_link("Analyze", "/analyze"),
                nav_link("History", "/history"),
                nav_link("About", "/about"),
                spacing="2",
                border=f"1px solid {BORDER}",
                border_radius="999px",
                padding="0.3em",
                bg="rgba(255,255,255,0.92)",
            ),
            rx.button(
                "New Review",
                on_click=rx.redirect("/analyze"),
                bg=ACCENT,
                color="white",
                border_radius="999px",
                padding="0.55em 1.05em",
                _hover={"bg": ACCENT_DARK},
            ),
            align="center",
            flex_wrap="wrap",
            width="100%",
            max_width="1080px",
            margin="0 auto",
            padding="0.85em 1.2em",
        ),
        border_bottom=f"1px solid {BORDER}",
        bg="rgba(248,250,252,0.9)",
        box_shadow="0 8px 24px rgba(15, 23, 42, 0.05)",
        position="sticky",
        top="0",
        z_index="100",
    )