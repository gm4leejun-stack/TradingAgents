import unittest

from tradingagents.minimal_config import build_minimal_config


class MinimalConfigTests(unittest.TestCase):
    def test_build_minimal_config_uses_low_cost_defaults(self):
        config = build_minimal_config()

        self.assertEqual(config["quick_think_llm"], "gpt-5.4-mini")
        self.assertEqual(config["deep_think_llm"], "gpt-5.4-mini")
        self.assertEqual(config["openai_reasoning_effort"], "low")
        self.assertEqual(config["max_debate_rounds"], 1)
        self.assertEqual(config["max_risk_discuss_rounds"], 1)


if __name__ == "__main__":
    unittest.main()
