from __future__ import annotations

from tradingagents.default_config import DEFAULT_CONFIG


def build_minimal_config(base_config: dict | None = None) -> dict:
    """Return a lowest-cost configuration for quick smoke runs."""
    config = (base_config or DEFAULT_CONFIG).copy()
    config["quick_think_llm"] = "gpt-5.4-mini"
    config["deep_think_llm"] = "gpt-5.4-mini"
    config["openai_reasoning_effort"] = "low"
    config["max_debate_rounds"] = 1
    config["max_risk_discuss_rounds"] = 1
    return config
