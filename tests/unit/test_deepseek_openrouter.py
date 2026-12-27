"""Regression coverage for DeepSeek's migration to OpenRouter."""

import json
from unittest.mock import Mock, patch

import pytest
import yaml
from lib.llm_manager import LLM_CONFIG_FILE, LLMManager


def test_deepseek_openrouter_prediction(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-openrouter")
    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)

    with LLM_CONFIG_FILE.with_name("tip_genius_config.yaml").open(
        encoding="utf-8"
    ) as f:
        assert "Deepseek-Chat" in yaml.safe_load(f)["llm_provider_options"]

    prediction = {
        "reasoning": "Home team is favoured.",
        "prediction": {"home": 2, "away": 1},
        "outlook": "Home win",
    }
    response = Mock()
    response.headers = {}
    response.json.return_value = {
        "choices": [{"message": {"content": json.dumps(prediction)}}]
    }
    with patch("lib.llm_manager.requests.post", return_value=response) as post:
        manager = LLMManager(provider="Deepseek-Chat")
        result = manager.get_prediction("Home: 2.1, Away: 3.4, draw: 3.1")

    assert json.loads(result) == prediction
    assert manager.provider == "deepseek-chat"
    post.assert_called_once()
    request = post.call_args.kwargs
    assert request["url"] == "https://openrouter.ai/api/v1/chat/completions"
    assert request["headers"]["authorization"] == "Bearer test-openrouter"
    assert request["headers"]["HTTP-Referer"] == "https://tip-genius.vercel.app"
    assert request["headers"]["X-Title"] == "Tip Genius"
    payload = request["json"]
    assert payload["model"] == "deepseek/deepseek-v4.1-flash-1214"
    assert payload["reasoning"] == {"enabled": False}
    assert "thinking" not in payload
    assert payload["response_format"] == {"type": "json_object"}
    assert payload["provider"] == {
        "sort": "price",
        "require_parameters": True,
        "max_price": {"prompt": 0.10, "completion": 0.40},
    }
    assert payload["messages"][-1] == {
        "role": "user",
        "content": "Home: 2.1, Away: 3.4, draw: 3.1",
    }
