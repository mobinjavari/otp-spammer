import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from spammer.console import ConsoleUI
from spammer.messages import Message


class OfflineTestCase(unittest.TestCase):
    def setUp(self) -> None:
        for target in ("socket.socket", "socket.create_connection", "socket.getaddrinfo"):
            self.enterContext(
                patch(target, side_effect=AssertionError("Network access is forbidden"))
            )


class ConsoleTests(OfflineTestCase):
    def test_style_aliases(self) -> None:
        for symbol, style in (
            ("+", "success"),
            ("*", "warning"),
            ("-", "error"),
            ("@", "info"),
            ("#", "header"),
        ):
            with self.subTest(symbol=symbol):
                self.assertEqual(
                    ConsoleUI.format_styled(symbol, "Message"),
                    ConsoleUI.format_styled(style, "Message"),
                )

    def test_unknown_style_falls_back_to_header(self) -> None:
        self.assertEqual(
            ConsoleUI.format_styled("unknown", "Message"),
            ConsoleUI.format_styled("header", "Message"),
        )

    def test_indicator_blinks_only_for_warnings_and_errors(self) -> None:
        for style in ("success", "warning", "error", "info", "header"):
            with self.subTest(style=style):
                output = ConsoleUI.format_styled(style, "Message")
                self.assertEqual(ConsoleUI.BLINK in output, style in {"warning", "error"})

    def test_menu_contains_both_options(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            ConsoleUI.display_menu()
        self.assertIn("SMS", output.getvalue())
        self.assertIn("Call", output.getvalue())

    def test_banner_and_heart_have_reset_code(self) -> None:
        for display in (ConsoleUI.display_banner, ConsoleUI.display_heart):
            with self.subTest(display=display):
                output = io.StringIO()
                with redirect_stdout(output):
                    display()
                self.assertTrue(output.getvalue().endswith(f"{ConsoleUI.RESET}\n"))

    def test_clear_screen_uses_platform_command(self) -> None:
        with patch("spammer.console.os.system") as system:
            ConsoleUI.clear_screen()
        system.assert_called_once()
        self.assertIn(system.call_args.args[0], {"clear", "cls"})


class MessageTests(OfflineTestCase):
    def test_message_styles(self) -> None:
        for method, style in (
            (Message.show_success, "success"),
            (Message.show_warning, "warning"),
            (Message.show_error, "error"),
            (Message.show_info, "info"),
        ):
            with self.subTest(style=style):
                self.assertEqual(method("Message"), ConsoleUI.format_styled(style, "Message"))

    def test_confirmation_retains_existing_behavior(self) -> None:
        cases = (("", True), ("Y", True), ("yes", True), ("n", False), ("NO", False))
        for answer, expected in cases:
            with self.subTest(answer=answer), patch("builtins.input", return_value=answer):
                self.assertEqual(Message.confirm_action("Continue?"), expected)

    def test_prompt_refresh(self) -> None:
        with patch("builtins.input", return_value="") as prompt:
            Message.prompt_refresh()
        prompt.assert_called_once()

    def test_exit_message(self) -> None:
        self.assertIn("You exited the program!", Message.show_exit())
