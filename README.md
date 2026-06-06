# cache-lab

Command-line cache simulator for comparing LRU, LFU, and FIFO eviction behavior on repeatable access traces.

## Why

Caching policies can feel abstract until you can replay the same workload through different strategies. `cache-lab` keeps the implementation small and testable so the behavior is easy to reason about.

## Usage

```bash
python -m cache_lab --policy lru --capacity 3 A B C A D A E
python -m cache_lab --policy lfu --capacity 3 < traces/example.txt
python -m cache_lab --policy fifo --capacity 3 A B C A D
```

Example output:

```text
policy=lru capacity=3 hits=2 misses=5 hit_rate=28.57%
```

## Development

```bash
python -m unittest discover -s tests
```

The package also exposes a `cache-lab` console script when installed with `pip install -e .`.

## Policies

- `lru`: evicts the least recently used key.
- `lfu`: evicts the least frequently used key, then oldest key on ties.
- `fifo`: evicts the oldest inserted key, regardless of recent hits.
