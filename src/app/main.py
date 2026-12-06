
import logging

from app.organizer import organize_note
from app.llm_client import LLMClientError
from app.config import ConfigurationError


logger = logging.getLogger(__name__)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )

    logger.info("Iniciando a aplicação.")

    print("=== Organizador de Anotações ===")

    note = input("\nDigite sua anotação:\n> ").strip()

    if not note:
        logger.warning("Execução encerrada: anotação vazia.")

        print("\nA anotação não pode estar vazia.")
        return

    try:
        result = organize_note(note)

    except (ConfigurationError, LLMClientError) as error:
        logger.error(
            "Falha durante a execução. Tipo de erro: %s",
            type(error).__name__
        )

        print(f"\nErro: {error}")
        return

    logger.info("Anotação organizada com sucesso.")

    print("\n=== Anotação organizada ===\n")
    print(result)


if __name__ == "__main__":
    main()
