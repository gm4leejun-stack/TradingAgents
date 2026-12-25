from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv


def ensure_repo_root_on_path(script_path: Path) -> None:
    repo_root = str(script_path.resolve().parent.parent)
    if sys.path[0] != repo_root:
        sys.path.insert(0, repo_root)


ensure_repo_root_on_path(Path(__file__))

from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.minimal_config import build_minimal_config


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="Run TradingAgents with the cheapest practical config.")
    parser.add_argument("--ticker", default="SPY", help="Ticker symbol, e.g. SPY")
    parser.add_argument("--date", required=True, help="Analysis date in YYYY-MM-DD format")
    args = parser.parse_args()

    graph = TradingAgentsGraph(
        selected_analysts=["market"],
        config=build_minimal_config(),
        debug=True,
    )

    _, decision = graph.propagate(args.ticker, args.date)
    print(decision)


if __name__ == "__main__":
    main()
