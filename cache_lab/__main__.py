import argparse
import sys
from typing import Optional

from .cache import simulate


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Replay cache access traces through LRU or LFU.")
    parser.add_argument("--policy", choices=["lru", "lfu", "fifo"], required=True)
    parser.add_argument("--capacity", type=int, required=True)
    parser.add_argument("keys", nargs="*", help="Access trace keys. If omitted, stdin is used.")
    args = parser.parse_args(argv)

    trace = args.keys or sys.stdin.read().split()
    result = simulate(args.policy, args.capacity, trace)
    print(
        f"policy={result.policy} capacity={result.capacity} "
        f"hits={result.hits} misses={result.misses} hit_rate={result.hit_rate:.2%}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
