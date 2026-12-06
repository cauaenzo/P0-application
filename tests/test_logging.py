
import unittest
from unittest.mock import Mock, patch

from app.main import main
from app.llm_client import generate_response, LLMClientError


class TestApplicationLogging(unittest.TestCase):

    @patch("app.main.print")
    @patch("app.main.organize_note", return_value="Nota organizada")
    @patch("builtins.input", return_value="Minha anotação")
    def test_successful_execution_logs_without_sensitive_content(
        self,
        mock_input,
        mock_organize,
        mock_print
    ):
        with self.assertLogs("app.main", level="INFO") as captured:
            main()

        log_output = "\n".join(captured.output)

        self.assertIn("Iniciando a aplicação", log_output)
        self.assertIn("Anotação organizada com sucesso", log_output)

        self.assertNotIn("Minha anotação", log_output)
        self.assertNotIn("Nota organizada", log_output)

    @patch("app.main.print")
    @patch("app.main.organize_note")
    @patch("builtins.input", return_value="   ")
    def test_empty_input_generates_warning(
        self,
        mock_input,
        mock_organize,
        mock_print
    ):
        with self.assertLogs("app.main", level="WARNING") as captured:
            main()

        log_output = "\n".join(captured.output)

        self.assertIn("anotação vazia", log_output)

        mock_organize.assert_not_called()

    @patch("app.main.print")
    @patch("app.main.organize_note")
    @patch("builtins.input", return_value="Minha anotação")
    def test_application_error_generates_log(
        self,
        mock_input,
        mock_organize,
        mock_print
    ):
        mock_organize.side_effect = LLMClientError(
            "Falha com valor-sensivel."
        )

        with self.assertLogs("app.main", level="ERROR") as captured:
            main()

        log_output = "\n".join(captured.output)

        self.assertIn("Falha durante a execução", log_output)
        self.assertIn("LLMClientError", log_output)
        self.assertNotIn("valor-sensivel", log_output)
        self.assertNotIn("chave-de-teste", log_output)


class TestLLMClientLogging(unittest.TestCase):

    @patch("app.llm_client.load_llm_config")
    @patch("app.llm_client.requests.post")
    def test_successful_request_generates_logs(
        self,
        mock_post,
        mock_config
    ):
        mock_config.return_value = Mock(
            api_key="chave-de-teste",
            base_url="https://example.com/v1",
            model="modelo-teste",
            max_tokens=2048,
            temperature=1.0,
            timeout=60
        )

        mock_response = Mock()
        mock_response.json.return_value = {
            "choices": [
                {"message": {"content": "Nota organizada"}}
            ]
        }
        mock_response.raise_for_status.return_value = None

        mock_post.return_value = mock_response

        with self.assertLogs(
            "app.llm_client",
            level="INFO"
        ) as captured:
            result = generate_response(
                "Prompt do sistema",
                "Minha anotação"
            )

        log_output = "\n".join(captured.output)

        self.assertEqual(result, "Nota organizada")

        self.assertIn("Enviando requisição", log_output)
        self.assertIn("concluída com sucesso", log_output)

        self.assertNotIn("chave-de-teste", log_output)
        self.assertNotIn("Minha anotação", log_output)
        self.assertNotIn("Prompt do sistema", log_output)
        self.assertNotIn("Nota organizada", log_output)


if __name__ == "__main__":
    unittest.main()
