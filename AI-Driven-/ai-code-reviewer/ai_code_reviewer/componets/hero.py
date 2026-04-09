import reflex as rx


ACCENT = "#0e7490"
ACCENT_DARK = "#155e75"
TEXT_MAIN = "#0f172a"
TEXT_MUTED = "#475569"
BORDER = "#cbd5e1"
CODE_BG = "#0b1120"


def hero():
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.badge("Production-ready reviews", bg="#cffafe", color=ACCENT_DARK),
                rx.heading(
                    "Professional Python Reviews in Seconds",
                    size="8",
                    color=TEXT_MAIN,
                    line_height="1.1",
                    font_family="Space Grotesk, ui-sans-serif",
                ),
                rx.text(
                    "Upload a Python file or paste code to get a clear, structured review with readability, style, and quality suggestions.",
                    size="4",
                    color=TEXT_MUTED,
                    max_width="620px",
                ),
                rx.hstack(
                    rx.button(
                        "Start Reviewing",
                        size="3",
                        bg=ACCENT,
                        color="white",
                        _hover={"bg": ACCENT_DARK},
                        on_click=lambda: rx.redirect("/analyze"),
                    ),
                    rx.button(
                        "Learn More",
                        size="3",
                        variant="outline",
                        border=f"1px solid {BORDER}",
                        color=TEXT_MAIN,
                        on_click=lambda: rx.redirect("/about"),
                    ),
                    spacing="3",
                ),
                spacing="4",
                align="start",
                width="100%",
            ),
            rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.badge("Readability", bg="#dcfce7", color="#166534"),
                        rx.badge("PEP8", bg="#ede9fe", color="#5b21b6"),
                        rx.badge("Safety", bg="#fee2e2", color="#991b1b"),
                        spacing="2",
                    ),
                    rx.text("Review Summary", weight="bold", size="3", color="white"),
                    rx.text(
                        "- Function names are descriptive\n- 2 long functions should be split\n- Add docstrings to exported utilities",
                        white_space="pre-wrap",
                        font_family="JetBrains Mono, ui-monospace",
                        color="#cbd5e1",
                        size="2",
                    ),
                    align="start",
                    spacing="3",
                ),
                bg=CODE_BG,
                border_radius="16px",
                padding="1.2em",
                width="100%",
                max_width="390px",
                border="1px solid #1e293b",
            ),
            spacing="8",
            align="center",
            justify="between",
            width="100%",
            flex_wrap="wrap",
        ),
        background="radial-gradient(circle at 15% 20%, #cffafe 0%, #eff6ff 45%, #f8fafc 100%)",
        border=f"1px solid {BORDER}",
        border_radius="22px",
        padding="2.4em",
        margin_top="1.2em",
    )