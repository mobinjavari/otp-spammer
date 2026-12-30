"""Console styling and ASCII artwork."""

import os
from typing import ClassVar


class ConsoleUI:
    """Format and display the console interface."""

    # ANSI Color Codes with Cyberpunk/Hacker theme
    NEON_PINK: ClassVar[str] = "\033[38;5;198m"
    NEON_GREEN: ClassVar[str] = "\033[38;5;46m"
    NEON_BLUE: ClassVar[str] = "\033[38;5;51m"
    ACID_GREEN: ClassVar[str] = "\033[38;5;118m"
    NEON_ORANGE: ClassVar[str] = "\033[38;5;208m"
    NEON_RED: ClassVar[str] = "\033[38;5;196m"
    RESET: ClassVar[str] = "\033[0m"
    BOLD: ClassVar[str] = "\033[1m"
    BLINK: ClassVar[str] = "\033[5m"

    # Message style mapping with cyberpunk theme
    _STYLES: ClassVar[dict[str, str]] = {
        "success": ACID_GREEN,
        "warning": NEON_ORANGE,
        "error": NEON_RED,
        "info": NEON_BLUE,
        "header": NEON_PINK,
    }

    _SYMBOLS: ClassVar[dict[str, str]] = {
        "+": "success",
        "*": "warning",
        "-": "error",
        "@": "info",
        "#": "header",
    }

    @classmethod
    def format_styled(cls, action: str, message: str = "") -> str:
        """Return a styled message with the corresponding status indicator."""
        style = cls._SYMBOLS.get(action, action)
        color = cls._STYLES.get(style, cls.NEON_PINK)
        indicator = f"{cls.BLINK}●{cls.RESET}" if style in {"error", "warning"} else "●"

        return f"[{color}{indicator}{cls.RESET}] {color}{message}{cls.RESET}"

    @classmethod
    def display_banner(cls) -> None:
        """Display the welcome banner with ASCII art."""
        print(
            cls.NEON_GREEN
            + cls.BOLD
            + """
──────────────────████
─────────────────█░░███
─────────────────█░░████
──────────────────███▒██─────████████
────────████████─────█▒█──████▒▒▒▒▒▒████
──────███▒▒▒▒▒▒████████████░░████▒▒▒▒▒███
────██▒▒▒▒░▒▒████░░██░░░░██░░░░░█▒▒▒▒▒▒▒███
───██▒▒░░░░▒██░░░░░█▒░░░░░██▒░░░░░░░▒▒▒▒▒▒█
──██▒░░░░░▒░░░░░░░░░▒░░░░░░░▒▒░░░░░░░▒▒▒▒▒██
──█░░░░░░▒░░░██░░░░░░░░░░░░░██░░░░░░░░▒▒▒▒▒█
──█░░░░░░░░█▒▒███░░░░░░░░░█▒▒███░░░░░░░▒▒▒▒█
──█░░░░░░░████████░░░░░░░████████░░░░░░▒▒▒▒█
──█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒█
──██░░░█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░█░▒▒▒▒█
───█░░░░██░█░░░░░░░░░░░░░░░░░░░░░░░███▒▒▒▒▒█
───█▒▒░░░░█████░░░█░░░░██░░░██░░████░▒▒▒▒▒▒█
───██▒▒░░░░░█████████████████████░░░▒▒▒▒▒▒██
────██▒▒▒▒░░░░░██░░░███░░░██░░░█░░░▒▒▒▒▒▒██
─────███▒▒▒░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒█████
───────███▒▒▒▒▒▒░░░░░░░░░░░░░▒▒▒▒▒▒████
──────────██████████████████████████

╻ ╻┏━╸╻  ┏━╸┏━┓┏┳┓┏━╸   ╺┳╸┏━┓   ┏━┓┏━┓┏━┓┏┳┓┏┳┓┏━╸┏━┓
┃╻┃┣╸ ┃  ┃  ┃ ┃┃┃┃┣╸     ┃ ┃ ┃   ┗━┓┣━┛┣━┫┃┃┃┃┃┃┣╸ ┣┳┛
┗┻┛┗━╸┗━╸┗━╸┗━┛╹ ╹┗━╸    ╹ ┗━┛   ┗━┛╹  ╹ ╹╹ ╹╹ ╹┗━╸╹┗╸
"""
            + cls.RESET
        )

    @classmethod
    def display_heart(cls) -> None:
        """Display heart ASCII art."""
        print(
            cls.NEON_PINK
            + cls.BOLD
            + """
────────────────────▒
───────────────────░█
──────────────────███
─────────────────██ღ█
────────────────██ღ▒█──────▒█
───────────────██ღ░▒█───────██
───────────────█ღ░░ღ█──────█ღ▒█
──────────────█▒ღ░▒ღ░█───██░ღღ█
─────────────░█ღ▒░░▒ღ░████ღღღ█
─────░───────█▒ღ▒░░░▒ღღღ░ღღღ██─────░█
─────▓█─────░█ღ▒░░░░░░░▒░ღღ██─────▓█░
─────██─────█▒ღ░░░░░░░░░░ღ█────▓▓██
─────██────██ღ▒░░░░░░░░░ღ██─░██ღ▒█
────██ღ█──██ღ░▒░░░░░░░░░░ღ▓██▒ღღ█
────█ღღ▓██▓ღ░░░▒░░░░░░░░▒░ღღღ░░▓█
───██ღ▒▒ღღ░░ღღღღ░░▒░░░░ ღღღღ░░ღღღ██
───█ღ▒ღღ█████████ღღ▒░ღ██████████ღ▒█░
──██ღღ▒████████████ღღ████████████░ღ█▒
──█░ღღ████████████████████████████ღღ█
──█▒ღ██████████████████████████████ღ█
──██ღღ████████████████████████████ღ██
───██ღღ██████████████████████████ღ██
────░██ღღ██████████████████████ღღ██
──────▓██ღ▒██████████████████▒ღ██
─────░──░███ღ▒████████████▒ღ███
──────░░───▒██ღღ████████▒ღ██
─────────────▒██ღ██████ღ██
───────────────██ღ████ღ█
─────────────────█ღ██ღ█
──────────────────█ღღ█
──────────────────█ღ█░
───────────────────██░
"""
            + cls.RESET
        )

    @classmethod
    def display_menu(cls) -> None:
        """Display the main menu options."""
        print(
            cls.NEON_GREEN
            + """
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ SMS                        ┃   1   ┃
┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━╋━━━━━━━┫
┃ Call                       ┃   2   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┻━━━━━━━┛
"""
            + cls.RESET
        )

    @staticmethod
    def clear_screen() -> None:
        """Clear the console screen."""
        os.system("clear" if os.name == "posix" else "cls")
