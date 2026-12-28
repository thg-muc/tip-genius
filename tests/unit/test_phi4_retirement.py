"""Protect historical Phi-4 statistics from the announced endpoint redirection."""

import yaml
from lib.llm_manager import LLM_CONFIG_FILE


def test_phi4_is_retired_but_configuration_is_preserved() -> None:
    with LLM_CONFIG_FILE.with_name("tip_genius_config.yaml").open(
        encoding="utf-8"
    ) as f:
        providers = yaml.safe_load(f)["llm_provider_options"]
    with LLM_CONFIG_FILE.open(encoding="utf-8") as f:
        configs = yaml.safe_load(f)

    assert "Microsoft-Phi-Medium" not in providers
    assert "Meta-Llama-Mid" in providers
    assert "Google-Gemma-Medium" in providers
    assert configs["microsoft-phi-medium"]["model"] == "microsoft/phi-4"
    assert all(provider.lower() in configs for provider in providers)
