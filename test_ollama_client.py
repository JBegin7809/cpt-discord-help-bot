# CPT Discord Help Bot
# Automated testing for Ollama API integration

import unittest
from unittest.mock import MagicMock, patch

import httpx
from ollama import ResponseError

from ollama_client import get_ollama_response


class TestOllamaClient(unittest.TestCase):

    def setUp(self):
        # Use a predictable model configuration
        model_patch = patch("ollama_client.OLLAMA_MODEL", "helpbot")
        model_patch.start()
        self.addCleanup(model_patch.stop)

        # Mock the Ollama API to prevent live requests
        client_patch = patch("ollama_client.ollama_client")
        self.mock_client = client_patch.start()
        self.addCleanup(client_patch.stop)

    def set_response(self, content):
        # Create a simulated AI response
        response = MagicMock()
        response.message.content = content
        self.mock_client.chat.return_value = response

    def test_valid_response(self):
        self.set_response("Python is a programming language.")

        self.assertEqual(
            get_ollama_response("What is Python?"),
            "Python is a programming language."
        )

        self.mock_client.chat.assert_called_once()

    def test_response_whitespace(self):
        self.set_response("  Valid response.  ")

        self.assertEqual(
            get_ollama_response("Test question"),
            "Valid response."
        )

    def test_empty_response(self):
        self.set_response("")

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI returned an empty response. Please try again."
        )

    def test_whitespace_only_response(self):
        self.set_response("   ")

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI returned an empty response. Please try again."
        )

    def test_none_response(self):
        self.set_response(None)

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI returned an empty response. Please try again."
        )

    def test_invalid_response_type(self):
        self.set_response(123)

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI returned an empty response. Please try again."
        )

    def test_request_timeout(self):
        self.mock_client.chat.side_effect = httpx.ReadTimeout(
            "Simulated timeout"
        )

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI server took too long to respond. Please try again later."
        )

    def test_connection_failure(self):
        self.mock_client.chat.side_effect = httpx.ConnectError(
            "Simulated connection failure"
        )

        self.assertEqual(
            get_ollama_response("Test question"),
            "Unable to connect to the AI server. Please try again later."
        )

    def test_builtin_connection_error(self):
        self.mock_client.chat.side_effect = ConnectionError(
            "Simulated connection failure"
        )

        self.assertEqual(
            get_ollama_response("Test question"),
            "Unable to connect to the AI server. Please try again later."
        )

    def test_ollama_api_error(self):
        self.mock_client.chat.side_effect = ResponseError(
            "Model not found",
            status_code=404
        )

        self.assertEqual(
            get_ollama_response("Test question"),
            "The AI server returned an error. Please try again later."
        )

    def test_missing_model(self):
        with patch("ollama_client.OLLAMA_MODEL", ""):
            self.assertEqual(
                get_ollama_response("Test question"),
                "The AI model has not been configured yet."
            )

        self.mock_client.chat.assert_not_called()

    def test_unexpected_error(self):
        self.mock_client.chat.side_effect = RuntimeError(
            "Simulated unexpected error"
        )

        self.assertEqual(
            get_ollama_response("Test question"),
            "An unexpected error occurred. Please try again later."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)