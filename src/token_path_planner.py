"""Simulate token routing corridors for the Token Path Pathfinder project."""

import random
from typing import List

try:
    from config import DEFAULTS
except ImportError:  # allow direct module runs
    from .config import DEFAULTS

TOKENS = [
    "ETH", "DAI", "USDC", "WBTC", "UNI", "LINK", "AAVE", "SUSHI", "CRV", "FRAX",
]

HIGHLIGHTS = {
    "high": "has deep liquidity in the demo network",
    "medium": "faces mild slippage but a clear utility case",
    "low": "relies on thin pools and narrative bridges",
}

POOL_TIERS = {
    "stable": 0.0005,
    "balanced": 0.003,
    "volatile": 0.01,
}


def build_path(length: int = 4) -> List[str]:
    """Assemble a plausible token path that flips between on-chain and narrative hops."""
    path = [random.choice(TOKENS)]
    while len(path) < length:
        next_token = random.choice(TOKENS)
        if next_token != path[-1]:
            path.append(next_token)
    return path


def annotate_path(path: List[str]) -> List[str]:
    """Attach short highlights to each hop so the output feels narrative."""
    return [f"{token}: {random.choice(list(HIGHLIGHTS.values()))}" for token in path]


def select_fee_tier() -> str:
    """Pick a mock fee tier to annotate each report with a texture cue."""
    tier = random.choice(list(POOL_TIERS.keys()))
    fee = POOL_TIERS[tier]
    return f"{tier.capitalize()} tier ({fee * 100:.3f}% fee)"


def sample_report(length: int = 4) -> str:
    """Create a simple textual report for a single token path."""
    path = build_path(length)
    highlights = annotate_path(path)
    highlights.append(f"Fee tier: {select_fee_tier()}")
    return "\n".join(highlights)


def main() -> None:
    """Generate a few token path snippets and print them."""
    print("Token Path Pathfinder report:\n")
    for rank in range(DEFAULTS.get("report_count", 3)):
        print(f"Path #{rank + 1}")
        print(sample_report(length=5))
        print("---")


if __name__ == "__main__":
    main()
