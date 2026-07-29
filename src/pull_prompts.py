"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml
"""

import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import (
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)

from utils import check_env_vars, print_section_header, save_yaml


load_dotenv()


PROMPT_HUB_NAME = "leonanluppi/bug_to_user_story_v1"
OUTPUT_FILE = Path("prompts/bug_to_user_story_v1.yml")


def pull_prompts_from_langsmith() -> bool:
    """
    Faz pull do prompt inicial no LangSmith Prompt Hub e salva em YAML.

    Returns:
        True quando o prompt é obtido e salvo com sucesso.
        False quando ocorre algum erro.
    """
    print_section_header("Pull do prompt inicial no LangSmith")

    try:
        print(f"Prompt remoto: {PROMPT_HUB_NAME}")
        print("Conectando ao LangSmith Prompt Hub...")

        prompt = hub.pull(PROMPT_HUB_NAME)

        print("✅ Prompt obtido com sucesso.")
        print(f"Tipo retornado: {type(prompt).__name__}")

        system_prompt = ""
        user_prompt = ""

        for message in prompt.messages:
            if isinstance(message, SystemMessagePromptTemplate):
                system_prompt = message.prompt.template

            elif isinstance(message, HumanMessagePromptTemplate):
                user_prompt = message.prompt.template

        if not system_prompt:
            raise ValueError(
                "Não foi possível localizar a mensagem System no prompt recebido."
            )

        if not user_prompt:
            raise ValueError(
                "Não foi possível localizar a mensagem Human no prompt recebido."
            )

        yaml_data = {
            "bug_to_user_story_v1": {
                "description": (
                    "Prompt para converter relatos de bugs em User Stories"
                ),
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "version": "v1",
                "source": PROMPT_HUB_NAME,
                "tags": [
                    "bug-analysis",
                    "user-story",
                    "product-management",
                ],
            }
        }

        if not save_yaml(yaml_data, str(OUTPUT_FILE)):
            return False

        print(f"✅ Prompt salvo em: {OUTPUT_FILE}")
        return True

    except Exception as error:
        print(f"❌ Erro ao fazer pull do prompt: {error}")
        return False


def main() -> int:
    """Executa o fluxo principal do script."""
    if not check_env_vars(["LANGSMITH_API_KEY"]):
        return 1

    return 0 if pull_prompts_from_langsmith() else 1


if __name__ == "__main__":
    sys.exit(main())