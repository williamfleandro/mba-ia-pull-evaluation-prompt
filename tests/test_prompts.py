"""
Testes automatizados para validação do prompt otimizado.
"""

import re
import sys
from pathlib import Path

import pytest
import yaml


# Adiciona o diretório src ao path para permitir importações locais.
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


PROMPT_FILE = (
    Path(__file__).parent.parent
    / "prompts"
    / "bug_to_user_story_v2.yml"
)

PROMPT_KEY = "bug_to_user_story_v2"


def load_prompts(file_path: Path) -> dict:
    """
    Carrega o conteúdo de um arquivo YAML.

    Args:
        file_path: Caminho do arquivo YAML.

    Returns:
        Conteúdo do YAML convertido em dicionário.
    """
    with file_path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ValueError("O arquivo YAML deve conter um dicionário.")

    return data


@pytest.fixture
def prompt_data() -> dict:
    """
    Retorna os dados internos do prompt v2 para os testes.
    """
    yaml_data = load_prompts(PROMPT_FILE)

    assert PROMPT_KEY in yaml_data, (
        f"A chave '{PROMPT_KEY}' não foi encontrada no YAML."
    )

    return yaml_data[PROMPT_KEY]


class TestPrompts:
    def test_prompt_has_system_prompt(self, prompt_data: dict):
        """
        Verifica se o campo system_prompt existe e não está vazio.
        """
        assert "system_prompt" in prompt_data
        assert isinstance(prompt_data["system_prompt"], str)
        assert prompt_data["system_prompt"].strip()

    def test_prompt_has_role_definition(self, prompt_data: dict):
        """
        Verifica se o prompt define uma persona especializada.
        """
        system_prompt = prompt_data["system_prompt"].lower()

        expected_roles = [
            "product manager",
            "gerente de produto",
            "analista de produto",
        ]

        assert any(role in system_prompt for role in expected_roles), (
            "O system_prompt deve definir uma persona relacionada "
            "a Product Management."
        )

    def test_prompt_mentions_format(self, prompt_data: dict):
        """
        Verifica se o prompt exige Markdown ou User Story padrão.
        """
        system_prompt = prompt_data["system_prompt"].lower()

        required_terms = [
            "markdown",
            "user story",
            "como [persona",
            "critérios de aceitação",
        ]

        assert any(term in system_prompt for term in required_terms), (
            "O prompt deve exigir um formato estruturado em Markdown "
            "ou no padrão de User Story."
        )

    def test_prompt_has_few_shot_examples(self, prompt_data: dict):
        """
        Verifica se existem exemplos de entrada e saída.
        """
        system_prompt = prompt_data["system_prompt"].lower()

        assert "exemplo" in system_prompt
        assert "entrada:" in system_prompt
        assert "saída:" in system_prompt

        assert system_prompt.count("entrada:") >= 2, (
            "O prompt deve possuir pelo menos dois exemplos de entrada."
        )

        assert system_prompt.count("saída:") >= 2, (
            "O prompt deve possuir pelo menos dois exemplos de saída."
        )

    def test_prompt_no_todos(self, prompt_data: dict):
        """
        Garante que nenhum marcador TODO permaneceu no prompt.
        """
        complete_prompt = (
            str(prompt_data.get("system_prompt", ""))
            + "\n"
            + str(prompt_data.get("user_prompt", ""))
        )

        todo_pattern = re.compile(
            r"\[TODO\]|#\s*TODO\b|\bTODO\s*:",
            flags=re.IGNORECASE,
        )

        assert not todo_pattern.search(complete_prompt), (
            "O prompt ainda contém um marcador TODO."
        )

    def test_minimum_techniques(self, prompt_data: dict):
        """
        Verifica se ao menos duas técnicas foram declaradas.
        """
        techniques = prompt_data.get("techniques_applied", [])

        assert isinstance(techniques, list)
        assert len(techniques) >= 2, (
            "O prompt deve declarar ao menos duas técnicas."
        )

        normalized_techniques = {
            str(technique).lower()
            for technique in techniques
        }

        assert "few-shot-learning" in normalized_techniques, (
            "Few-shot Learning é obrigatório."
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])