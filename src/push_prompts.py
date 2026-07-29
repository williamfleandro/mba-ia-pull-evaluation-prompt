"""
Script para publicar prompts no LangSmith Prompt Hub.

Este script:
1. Lê os prompts YAML locais
2. Valida sua estrutura
3. Converte os dados em ChatPromptTemplate
4. Publica as versões v1 e v2 no LangSmith
5. Mantém cada versão como um prompt separado no Hub
"""

import os
import sys
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langsmith import Client

from utils import check_env_vars, load_yaml, print_section_header


load_dotenv()


PROMPTS_TO_PUSH = [
    {
        "key": "bug_to_user_story_v1",
        "file": Path("prompts/bug_to_user_story_v1.yml"),
        "name": "bug_to_user_story_v1",
    },
    {
        "key": "bug_to_user_story_v2",
        "file": Path("prompts/bug_to_user_story_v2.yml"),
        "name": "bug_to_user_story_v2",
    },
]


def validate_prompt(prompt_data: dict[str, Any]) -> tuple[bool, list[str]]:
    """
    Valida a estrutura mínima necessária para publicar um prompt.

    Args:
        prompt_data: Conteúdo interno do prompt carregado do YAML.

    Returns:
        Tupla contendo o status da validação e a lista de erros.
    """
    errors: list[str] = []

    required_fields = [
        "description",
        "system_prompt",
        "user_prompt",
        "version",
    ]

    for field in required_fields:
        value = prompt_data.get(field)

        if not value:
            errors.append(f"Campo obrigatório ausente ou vazio: {field}")

    system_prompt = str(prompt_data.get("system_prompt", ""))
    user_prompt = str(prompt_data.get("user_prompt", ""))

    if "[TODO]" in system_prompt or "[TODO]" in user_prompt:
        errors.append("O prompt ainda contém [TODO].")

    if "{bug_report}" not in user_prompt:
        errors.append(
            "O user_prompt deve conter a variável {bug_report}."
        )

    return len(errors) == 0, errors


def build_chat_prompt(prompt_data: dict[str, Any]) -> ChatPromptTemplate:
    """
    Converte o conteúdo YAML em um ChatPromptTemplate.

    Args:
        prompt_data: Conteúdo interno do prompt.

    Returns:
        ChatPromptTemplate pronto para publicação.
    """
    return ChatPromptTemplate.from_messages(
        [
            ("system", prompt_data["system_prompt"]),
            ("human", prompt_data["user_prompt"]),
        ]
    )


def push_prompt_to_langsmith(
    client: Client,
    prompt_identifier: str,
    prompt_data: dict[str, Any],
) -> bool:
    """
    Publica um prompt no LangSmith.

    Args:
        client: Cliente autenticado do LangSmith.
        prompt_identifier: Nome completo do prompt.
        prompt_data: Conteúdo interno do prompt.

    Returns:
        True em caso de sucesso; False em caso de falha.
    """
    try:
        is_valid, errors = validate_prompt(prompt_data)

        if not is_valid:
            print(f"❌ Prompt inválido: {prompt_identifier}")

            for error in errors:
                print(f"   - {error}")

            return False

        prompt = build_chat_prompt(prompt_data)

        tags = prompt_data.get("tags", [])

        url = client.push_prompt(
            prompt_identifier,
            object=prompt,
            is_public=True,
            description=prompt_data["description"],
            tags=tags,
        )

        print(f"✅ Prompt publicado: {prompt_identifier}")
        print(f"🔗 URL: {url}")

        return True

    except Exception as error:
        print(f"❌ Erro ao publicar {prompt_identifier}: {error}")
        return False


def main() -> int:
    """Executa a publicação dos prompts v1 e v2."""
    print_section_header("Publicação dos prompts no LangSmith")

    required_vars = [
        "LANGSMITH_API_KEY",
        "USERNAME_LANGSMITH_HUB",
    ]

    if not check_env_vars(required_vars):
        return 1

    username = os.getenv("USERNAME_LANGSMITH_HUB", "").strip()

    client = Client()

    published_prompts = 0

    for prompt_config in PROMPTS_TO_PUSH:
        file_path = prompt_config["file"]
        prompt_key = prompt_config["key"]
        prompt_name = prompt_config["name"]

        print_section_header(
            f"Processando {prompt_name}",
            char="-",
        )

        yaml_data = load_yaml(str(file_path))

        if not yaml_data:
            print(f"❌ Não foi possível carregar: {file_path}")
            continue

        prompt_data = yaml_data.get(prompt_key)

        if not prompt_data:
            print(
                f"❌ Chave '{prompt_key}' não encontrada em {file_path}"
            )
            continue

        prompt_identifier = f"{username}/{prompt_name}"

        success = push_prompt_to_langsmith(
            client=client,
            prompt_identifier=prompt_identifier,
            prompt_data=prompt_data,
        )

        if success:
            published_prompts += 1

    print_section_header("Resultado da publicação")

    print(
        f"Prompts publicados com sucesso: "
        f"{published_prompts}/{len(PROMPTS_TO_PUSH)}"
    )

    return 0 if published_prompts == len(PROMPTS_TO_PUSH) else 1


if __name__ == "__main__":
    sys.exit(main())