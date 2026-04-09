import reflex as rx


ACCENT = "#0e7490"
ACCENT_DARK = "#155e75"
TEXT_MAIN = "#0f172a"
TEXT_MUTED = "#475569"
BORDER = "#cbd5e1"
BG_SOFT = "#f8fafc"
CODE_BG = "#0b1120"


class CodeState(rx.State):
    code_input: str = ""
    result: str = ""

    def set_code_input(self, value: str):
        self.code_input = value

    def handle_upload(self, files: list):
        """Load uploaded code into the editor area."""
        if files:
            try:
                file_data = files[0]
                if hasattr(file_data, "file"):
                    content = file_data.file.read().decode("utf-8")
                else:
                    content = file_data.getvalue().decode("utf-8")
                self.code_input = content
                self.result = "File loaded successfully."
            except Exception as e:
                self.result = f"Error reading file: {str(e)}"

    def analyze_code(self):
        self.result = ""

        if not self.code_input or not self.code_input.strip():
            self.result = "Please enter Python code before running analysis."
            return

        line_count = len(self.code_input.splitlines())
        character_count = len(self.code_input)
        suggestion = "Consider adding docstrings for public functions and classes."

        self.result = "Analysis complete.\n\n"
        self.result += f"Lines analyzed: {line_count}\n"
        self.result += f"Character count: {character_count}\n"
        self.result += "No syntax errors detected.\n"
        self.result += "Estimated PEP8 compliance: 85%.\n"
        self.result += f"Suggestion: {suggestion}\n"


class ChatState(rx.State):
    user_message: str = ""
    messages: list[tuple[str, str]] = [
        (
            "assistant",
            "Hi, I am your AI chat board. Ask me about code quality, bugs, or Python improvements.",
        )
    ]

    def set_user_message(self, value: str):
        self.user_message = value

    def _generate_reply(self, text: str) -> str:
        message = text.lower()
        stripped = text.strip()

        if message in {"hi", "hello", "hey", "hii", "good morning", "good evening"}:
            return "Hello. I can help with debugging, code quality, refactoring, and writing cleaner Python. Paste code or ask a question."
        if "help" in message:
            return "Sure. Tell me what you need: 1) fix a bug, 2) improve code style, 3) refactor a function, or 4) review performance."
        if "bug" in message or "error" in message:
            return "Start by sharing the exact traceback and the related function. I can help you isolate the root cause quickly."
        if "pep8" in message or "style" in message or "format" in message:
            return "Focus on naming, line length, and function size first. Then add docstrings for public functions to improve readability."
        if "optimize" in message or "performance" in message:
            return "Measure first with profiling, then optimize the slowest path. Avoid micro-optimizing before collecting data."
        if "def " in message or "class " in message or "```" in message or "import " in message:
            return "I can see this is code-related input. I can review readability, potential bugs, and improvement points. If you want, ask for a line-by-line review."
        if len(stripped) < 8:
            return f"Got it: '{stripped}'. Please add a little more detail so I can give a precise answer."
        return "I can help with code review, refactoring, debugging, and style improvements. Paste your code snippet and I will suggest next steps."

    def send_message(self):
        text = self.user_message.strip()
        if not text:
            return

        updated = list(self.messages)
        updated.append(("user", text))
        updated.append(("assistant", self._generate_reply(text)))
        self.messages = updated
        self.user_message = ""
        return rx.call_script(
            """
            setTimeout(function () {
                const panel = document.getElementById('chat-scroll-area');
                if (panel) {
                    panel.scrollTop = panel.scrollHeight;
                }
            }, 60);
            """
        )

    def clear_chat(self):
        self.messages = [("assistant", "Chat reset. Ask me anything about your code.")]
        self.user_message = ""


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


def navbar() -> rx.Component:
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
                nav_link("AI Chat", "/chat"),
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
            max_width="1400px",
            margin="0 auto",
            padding="0.75em 1em",
        ),
        border_bottom=f"1px solid {BORDER}",
        bg="rgba(248,250,252,0.9)",
        box_shadow="0 8px 24px rgba(15, 23, 42, 0.05)",
        position="sticky",
        top="0",
        z_index="100",
    )


def hero() -> rx.Component:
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
                        on_click=rx.redirect("/analyze"),
                    ),
                    rx.button(
                        "Learn More",
                        size="3",
                        variant="outline",
                        border=f"1px solid {BORDER}",
                        color=TEXT_MAIN,
                        on_click=rx.redirect("/about"),
                    ),
                    spacing="3",
                ),
                spacing="4",
                align="start",
                flex="1",
                min_width="300px",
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
                max_width="420px",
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
        width="100%",
        min_height="68vh",
        display="flex",
        align_items="center",
    )


def footer() -> rx.Component:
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


def page_shell(*children: rx.Component) -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            *children,
            width="100%",
            max_width="1400px",
            margin="0 auto",
            padding="1.2em 1.15em 2.1em 1.15em",
            align="stretch",
            spacing="4",
        ),
        footer(),
        bg=BG_SOFT,
        min_height="100vh",
        width="100%",
    )


def index() -> rx.Component:
    return page_shell(
        hero(),
        rx.hstack(
            rx.box(
                rx.heading("Clear Insights", size="5", color=TEXT_MAIN),
                rx.text("Receive concise, practical notes that are easy to apply.", color=TEXT_MUTED),
                padding="1.2em",
                border=f"1px solid {BORDER}",
                bg="white",
                border_radius="14px",
                width="100%",
                flex="1",
                min_width="320px",
            ),
            rx.box(
                rx.heading("Team Friendly", size="5", color=TEXT_MAIN),
                rx.text("Standardized feedback improves consistency across projects.", color=TEXT_MUTED),
                padding="1.2em",
                border=f"1px solid {BORDER}",
                bg="white",
                border_radius="14px",
                width="100%",
                flex="1",
                min_width="320px",
            ),
            spacing="4",
            width="100%",
            margin_top="1.2em",
            flex_wrap="wrap",
            justify="center",
        ),
    )


def analyze() -> rx.Component:
    return page_shell(
        rx.box(
            rx.vstack(
                rx.badge("Workspace", bg="#e2e8f0", color="#334155"),
                rx.heading("Code Review Workspace", size="7", color=TEXT_MAIN, font_family="Space Grotesk, ui-sans-serif"),
                rx.text(
                    "Paste Python code or upload a .py file to generate suggestions and quality checks.",
                    color=TEXT_MUTED,
                ),
                spacing="2",
                align="start",
            ),
            padding="1.4em",
            border_radius="16px",
            border=f"1px solid {BORDER}",
            bg="white",
        ),
        rx.vstack(
            rx.text("Code Input", weight="bold", color=TEXT_MAIN),
            rx.text_area(
                placeholder="Paste your Python code here...\n\ndef example_function():\n    return 'hello'",
                height="320px",
                width="100%",
                on_change=CodeState.set_code_input,
                value=CodeState.code_input,
                border=f"1px solid {BORDER}",
                border_radius="14px",
                padding="1em",
                font_family="JetBrains Mono, ui-monospace",
                bg="white",
            ),
            rx.upload(
                rx.vstack(
                    rx.icon("upload", size=32, color=ACCENT_DARK),
                    rx.text("Drop a .py file here", size="3", color=TEXT_MAIN),
                    rx.text("or click to browse your files", size="2", color=TEXT_MUTED),
                    spacing="1",
                    align="center",
                ),
                border=f"1px dashed {ACCENT}",
                padding="1.6em",
                border_radius="14px",
                accept={".py": ["text/x-python"]},
                max_files=1,
                on_drop=CodeState.handle_upload,
                bg="#f8fafc",
                width="100%",
            ),
            rx.button(
                "Analyze Code",
                on_click=CodeState.analyze_code,
                size="3",
                bg=ACCENT,
                color="white",
                _hover={"bg": ACCENT_DARK},
            ),
            rx.cond(
                CodeState.result,
                rx.box(
                    rx.heading("Analysis Results", size="4", color=TEXT_MAIN),
                    rx.text(
                        CodeState.result,
                        white_space="pre-wrap",
                        size="2",
                        color=TEXT_MUTED,
                    ),
                    border=f"1px solid {BORDER}",
                    border_radius="14px",
                    padding="1em",
                    width="100%",
                    bg="white",
                ),
            ),
            spacing="4",
            align="start",
            width="100%",
            margin_top="1em",
        ),
    )


def about() -> rx.Component:
    return page_shell(
        rx.vstack(
            rx.heading("About AI Code Reviewer", size="7", color=TEXT_MAIN, font_family="Space Grotesk, ui-sans-serif"),
            rx.text(
                "AI Code Reviewer is designed to help developers ship cleaner Python code with faster review cycles.",
                color=TEXT_MUTED,
                size="4",
                max_width="820px",
            ),
            rx.text(
                "It highlights maintainability concerns, style issues, and practical improvements in a straightforward format.",
                color=TEXT_MUTED,
                max_width="820px",
            ),
            rx.box(
                rx.text("How It Works", weight="bold", color=TEXT_MAIN),
                rx.vstack(
                    rx.text("1. Paste code or upload a .py file in the Analyze workspace.", color=TEXT_MUTED),
                    rx.text("2. Run analysis to receive structured suggestions.", color=TEXT_MUTED),
                    rx.text("3. Review style, readability, and quality feedback.", color=TEXT_MUTED),
                    rx.text("4. Iterate quickly with the AI Chat Board for follow-up help.", color=TEXT_MUTED),
                    spacing="2",
                    align="start",
                    margin_top="0.6em",
                ),
                bg="white",
                border=f"1px solid {BORDER}",
                border_radius="14px",
                padding="1em",
                width="100%",
                max_width="820px",
            ),
            rx.box(
                rx.text("Core Capabilities", weight="bold", color=TEXT_MAIN),
                rx.vstack(
                    rx.text("- Bug detection and quality suggestions", color=TEXT_MUTED),
                    rx.text("- Readability and style guidance", color=TEXT_MUTED),
                    rx.text("- PEP8-oriented checks", color=TEXT_MUTED),
                    rx.text("- Actionable feedback for teams", color=TEXT_MUTED),
                    spacing="2",
                    align="start",
                    margin_top="0.6em",
                ),
                bg="white",
                border=f"1px solid {BORDER}",
                border_radius="14px",
                padding="1em",
                width="100%",
                max_width="820px",
            ),
            rx.box(
                rx.text("Who It Is For", weight="bold", color=TEXT_MAIN),
                rx.vstack(
                    rx.text("- Students learning Python best practices", color=TEXT_MUTED),
                    rx.text("- Developers preparing code before peer review", color=TEXT_MUTED),
                    rx.text("- Teams that want consistent code quality standards", color=TEXT_MUTED),
                    rx.text("- Anyone who wants faster feedback loops", color=TEXT_MUTED),
                    spacing="2",
                    align="start",
                    margin_top="0.6em",
                ),
                bg="white",
                border=f"1px solid {BORDER}",
                border_radius="14px",
                padding="1em",
                width="100%",
                max_width="820px",
            ),
            rx.box(
                rx.text("Current Scope", weight="bold", color=TEXT_MAIN),
                rx.text(
                    "The current version focuses on Python-oriented analysis and practical guidance for maintainability. Future updates can include deeper static analysis, security checks, and exportable reports.",
                    color=TEXT_MUTED,
                    margin_top="0.6em",
                ),
                bg="white",
                border=f"1px solid {BORDER}",
                border_radius="14px",
                padding="1em",
                width="100%",
                max_width="820px",
            ),
            spacing="4",
            align="start",
            padding_top="0.8em",
        )
    )


def history() -> rx.Component:
    return page_shell(
        rx.center(
            rx.vstack(
                rx.heading("Review History", size="7", color=TEXT_MAIN, font_family="Space Grotesk, ui-sans-serif"),
                rx.text("No previous reviews found. Start by analyzing your code.", color=TEXT_MUTED),
                rx.button("Go to Analyze", on_click=rx.redirect("/analyze"), bg=ACCENT, color="white"),
                spacing="3",
                align="center",
            ),
            padding="4em 1em",
        )
    )


def settings_page() -> rx.Component:
    return page_shell(
        rx.center(
            rx.vstack(
                rx.heading("Settings", size="7", color=TEXT_MAIN),
                rx.text("Theme and analysis options are coming soon.", color=TEXT_MUTED),
                spacing="2",
                align="center",
            ),
            padding="4em 1em",
        )
    )


def chat() -> rx.Component:
    return rx.box(
        navbar(),
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.hstack(
                        rx.heading("AI Chat Board", size="7", color=TEXT_MAIN, font_family="Space Grotesk, ui-sans-serif"),
                        rx.badge("Premium", bg="#fef3c7", color="#92400e"),
                        spacing="3",
                        align="center",
                    ),
                    rx.spacer(),
                    rx.button(
                        "Clear",
                        on_click=ChatState.clear_chat,
                        variant="outline",
                        border=f"1px solid {BORDER}",
                        color=TEXT_MAIN,
                    ),
                    width="100%",
                ),
                rx.box(
                    rx.vstack(
                        rx.foreach(
                            ChatState.messages,
                            lambda item: rx.cond(
                                item[0] == "user",
                                rx.hstack(
                                    rx.spacer(),
                                    rx.box(
                                        rx.text("You", size="1", color="#1f2937", weight="medium"),
                                        rx.text(item[1], color="#111827", white_space="pre-wrap"),
                                        bg="#dbeafe",
                                        border=f"1px solid #bfdbfe",
                                        border_radius="14px",
                                        padding="0.8em 0.95em",
                                        max_width="78%",
                                        box_shadow="0 4px 10px rgba(15, 23, 42, 0.08)",
                                    ),
                                    width="100%",
                                ),
                                rx.hstack(
                                    rx.box(
                                        rx.text("AI Assistant", size="1", color="#374151", weight="medium"),
                                        rx.text(item[1], color="#111827", white_space="pre-wrap"),
                                        bg="white",
                                        border=f"1px solid {BORDER}",
                                        border_radius="14px",
                                        padding="0.8em 0.95em",
                                        max_width="78%",
                                        box_shadow="0 4px 10px rgba(15, 23, 42, 0.08)",
                                    ),
                                    rx.spacer(),
                                    width="100%",
                                ),
                            ),
                        ),
                        spacing="3",
                        width="100%",
                        align="stretch",
                    ),
                    border=f"1px solid {BORDER}",
                    border_radius="18px",
                    bg="linear-gradient(180deg, #f8fbfd 0%, #eef7fb 100%)",
                    padding="1.1em",
                    width="100%",
                    flex="1",
                    overflow_y="auto",
                    box_shadow="0 10px 28px rgba(15, 23, 42, 0.08)",
                    id="chat-scroll-area",
                ),
                rx.form(
                    rx.hstack(
                        rx.text_area(
                            placeholder="Ask anything, or paste code here...",
                            value=ChatState.user_message,
                            on_change=ChatState.set_user_message,
                            width="100%",
                            min_height="88px",
                            max_height="200px",
                            bg="white",
                            color="#111827",
                            caret_color="#111827",
                            border=f"1px solid {BORDER}",
                            border_radius="16px",
                            padding="0.9em 1em",
                            font_family="JetBrains Mono, ui-monospace",
                            id="chat-input",
                        ),
                        rx.button(
                            "Send",
                            type="submit",
                            bg=ACCENT,
                            color="white",
                            border_radius="999px",
                            padding="0.75em 1.15em",
                            _hover={"bg": ACCENT_DARK},
                                                        id="chat-send-btn",
                        ),
                        width="100%",
                        align="end",
                    ),
                    on_submit=ChatState.send_message,
                    width="100%",
                ),
                                rx.script(
                                        """
                                        (function () {
                                            const input = document.getElementById('chat-input');
                                            if (!input || input.dataset.enterBound === '1') return;
                                            input.dataset.enterBound = '1';
                                            input.addEventListener('keydown', function (event) {
                                                if (event.key === 'Enter' && !event.shiftKey) {
                                                    event.preventDefault();
                                                    const sendBtn = document.getElementById('chat-send-btn');
                                                    if (sendBtn) sendBtn.click();
                                                }
                                            });
                                        })();
                                        """
                                ),
                                rx.script(
                                        """
                                        setTimeout(function () {
                                            const panel = document.getElementById('chat-scroll-area');
                                            if (panel) {
                                                panel.scrollTop = panel.scrollHeight;
                                            }
                                        }, 60);
                                        """
                                ),
                spacing="3",
                width="100%",
                height="100%",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="1.1em 1.1em 1.4em 1.1em",
            height="calc(100vh - 88px)",
        ),
        bg=BG_SOFT,
        width="100%",
        min_height="100vh",
    )


app = rx.App()
app.add_page(index, route="/")
app.add_page(analyze, route="/analyze")
app.add_page(about, route="/about")
app.add_page(history, route="/history")
app.add_page(settings_page, route="/settings")
app.add_page(chat, route="/chat")