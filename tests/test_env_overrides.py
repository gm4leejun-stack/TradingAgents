import importlib
import os
import unittest
from unittest.mock import patch

import tradingagents.default_config as default_config
from tradingagents.llm_clients import model_catalog
from tradingagents.llm_clients.openai_client import OpenAIClient


class EnvironmentOverrideTests(unittest.TestCase):
    def test_openai_base_url_overrides_default_backend_url(self):
        with patch.dict(os.environ, {"OPENAI_BASE_URL": "http://42.240.140.106:4000/v1"}, clear=False):
            reloaded = importlib.reload(default_config)
            self.assertEqual(
                reloaded.DEFAULT_CONFIG["backend_url"],
                "http://42.240.140.106:4000/v1",
            )

        importlib.reload(default_config)

    def test_default_model_is_promoted_to_front_for_openai(self):
        with patch.dict(os.environ, {"TRADINGAGENTS_DEFAULT_MODEL": "gpt-5.4-mini"}, clear=False):
            reloaded = importlib.reload(model_catalog)
            self.assertEqual(reloaded.get_model_options("openai", "quick")[0][1], "gpt-5.4-mini")
            self.assertEqual(reloaded.get_model_options("openai", "deep")[0][1], "gpt-5.4-mini")

        importlib.reload(model_catalog)

    @patch("tradingagents.llm_clients.openai_client.NormalizedChatOpenAI")
    def test_custom_openai_base_url_disables_responses_api(self, mock_chat):
        client = OpenAIClient(
            "gpt-5.4-mini",
            base_url="http://42.240.140.106:4000/v1",
            provider="openai",
        )

        client.get_llm()

        self.assertNotIn("use_responses_api", mock_chat.call_args.kwargs)
        self.assertTrue(mock_chat.call_args.kwargs.get("streaming"))


if __name__ == "__main__":
    unittest.main()
