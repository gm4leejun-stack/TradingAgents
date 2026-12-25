import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_openai import ChatOpenAI

from tradingagents.llm_clients.openai_client import NormalizedChatOpenAI


class OpenAIStreamRetryTests(unittest.TestCase):
    def test_retries_once_on_empty_stream_error(self):
        model = NormalizedChatOpenAI(model="gpt-5.4-mini", api_key="test")

        with patch.object(
            ChatOpenAI,
            "invoke",
            side_effect=[ValueError("No generations found in stream."), AIMessage(content="OK")],
        ) as mock_invoke:
            result = model.invoke("hello")

        self.assertEqual(result.content, "OK")
        self.assertEqual(mock_invoke.call_count, 2)


if __name__ == "__main__":
    unittest.main()
