import os
import unittest
from unittest.mock import patch

from app.config import ConfigurationError, load_llm_config


class TestLLMConfig(unittest.TestCase):

    def setUp(self):
        self.environment = {
            "LLM_API_KEY": "chave-de-teste",
            "LLM_BASE_URL": "https://integrate.api.nvidia.com/v1/",
            "LLM_MODEL": "nvidia/nemotron-3.5-super-vl-120b-a12b"
        }

    @patch("app.config.load_dotenv")
    def test_missing_api_key(self, mock_load_dotenv):
        environment = {
            **self.environment,
            "LLM_API_KEY": ""
        }

        with patch.dict(os.environ, environment, clear=True):
            with self.assertRaisesRegex(
                ConfigurationError,
                "credencial de acesso não foi configurada"
            ):
                load_llm_config()

    @patch("app.config.load_dotenv")
    def test_invalid_base_url(self, mock_load_dotenv):
        environment = {
            **self.environment,
            "LLM_BASE_URL": "endereco-invalido"
        }

        with patch.dict(os.environ, environment, clear=True):
            with self.assertRaisesRegex(
                ConfigurationError,
                "endereço do serviço é inválido"
            ):
                load_llm_config()

    @patch("app.config.load_dotenv")
    def test_missing_model(self, mock_load_dotenv):
        environment = {
            **self.environment,
            "LLM_MODEL": ""
        }

        with patch.dict(os.environ, environment, clear=True):
            with self.assertRaisesRegex(
                ConfigurationError,
                "modelo de LLM não foi configurado"
            ):
                load_llm_config()

    @patch("app.config.load_dotenv")
    def test_load_valid_configuration_with_defaults(
        self,
        mock_load_dotenv
    ):
        with patch.dict(os.environ, self.environment, clear=True):
            config = load_llm_config()

        self.assertEqual(config.api_key, "chave-de-teste")
        self.assertEqual(
            config.base_url,
            "https://integrate.api.nvidia.com/v1"
        )
        self.assertEqual(
            config.model,
            "nvidia/nemotron-3.5-super-vl-120b-a12b"
        )
        self.assertEqual(config.max_tokens, 2048)
        self.assertEqual(config.temperature, 1.0)
        self.assertEqual(config.timeout, 60)

    @patch("app.config.load_dotenv")
    def test_load_custom_generation_configuration(
        self,
        mock_load_dotenv
    ):
        environment = {
            **self.environment,
            "LLM_MAX_TOKENS": "4096",
            "LLM_TEMPERATURE": "0.7",
            "LLM_TIMEOUT": "90",
        }

        with patch.dict(os.environ, environment, clear=True):
            config = load_llm_config()

        self.assertEqual(config.max_tokens, 4096)
        self.assertEqual(config.temperature, 0.7)
        self.assertEqual(config.timeout, 90)

    @patch("app.config.load_dotenv")
    def test_invalid_max_tokens(self, mock_load_dotenv):
        for value in ("abc", "0", "131073"):
            with self.subTest(value=value):
                environment = {
                    **self.environment,
                    "LLM_MAX_TOKENS": value,
                }

                with patch.dict(os.environ, environment, clear=True):
                    with self.assertRaises(ConfigurationError):
                        load_llm_config()

    @patch("app.config.load_dotenv")
    def test_invalid_temperature(self, mock_load_dotenv):
        for value in ("abc", "-0.1", "2.1", "nan", "inf"):
            with self.subTest(value=value):
                environment = {
                    **self.environment,
                    "LLM_TEMPERATURE": value,
                }

                with patch.dict(os.environ, environment, clear=True):
                    with self.assertRaises(ConfigurationError):
                        load_llm_config()

    @patch("app.config.load_dotenv")
    def test_invalid_timeout(self, mock_load_dotenv):
        for value in ("abc", "0", "-1"):
            with self.subTest(value=value):
                environment = {
                    **self.environment,
                    "LLM_TIMEOUT": value,
                }

                with patch.dict(os.environ, environment, clear=True):
                    with self.assertRaises(ConfigurationError):
                        load_llm_config()


if __name__ == "__main__":
    unittest.main()