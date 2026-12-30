"""User interaction messages and prompts."""

from .console import ConsoleUI


class Message:
    """Format messages and handle confirmation prompts."""

    @staticmethod
    def prompt_refresh() -> None:
        """Wait for the user to return to the menu."""
        input(ConsoleUI.format_styled("info", "Press enter to refresh the page "))

    @staticmethod
    def show_exit() -> str:
        """Return the exit message."""
        return ConsoleUI.format_styled("error", "You exited the program! ")

    @staticmethod
    def show_success(message: str) -> str:
        """Display a success message."""
        return ConsoleUI.format_styled("success", message)

    @staticmethod
    def show_error(message: str) -> str:
        """Display an error message."""
        return ConsoleUI.format_styled("error", message)

    @staticmethod
    def show_warning(message: str) -> str:
        """Display a warning message."""
        return ConsoleUI.format_styled("warning", message)

    @staticmethod
    def show_info(message: str) -> str:
        """Display an info message."""
        return ConsoleUI.format_styled("info", message)

    @staticmethod
    def confirm_action(action: str) -> bool:
        """Return False for a negative response and True otherwise."""
        prompt = ConsoleUI.format_styled("warning", f"{action} (Y/n): ")
        response = input(prompt).lower()
        return response not in {"n", "no"}
