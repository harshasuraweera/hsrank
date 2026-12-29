"""Binary retrieval metrics at a fixed cutoff. No model calls."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from itertools import islice
from statistics import fmean

__all__ = ["Score", "evaluate", "score"]


@dataclass(frozen=True)
class Score:
    k: int
    queries: int
    hit_rate: float
    precision: float
    recall: float
    mrr: float


def _ids(items: Iterable[str]) -> Iterable[str]:
    if isinstance(items, (str, bytes, Mapping)):
        raise TypeError("Pass an iterable of IDs, e.g. ['policy']")
    for item in items:
        if not isinstance(item, str) or not item.strip():
            raise ValueError("IDs must be non-empty strings")
        yield item


def score(retrieved: Iterable[str], relevant: Iterable[str], *, k: int = 3) -> Score:
    """Score one ranked list. Missing slots and repeated IDs earn no credit."""
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")
    if isinstance(retrieved, (set, frozenset)):
        raise TypeError("Retrieved IDs must be ranked")
    labels = set(_ids(relevant))
    if not labels:
        raise ValueError("Provide at least one relevant ID per query")
    hits = set()
    rr = 0.0
    for rank, item in enumerate(islice(_ids(retrieved), k), 1):
        if item in labels:
            if not hits:
                rr = 1 / rank
            hits.add(item)
    return Score(k, 1, float(bool(hits)), len(hits) / k, len(hits) / len(labels), rr)


def evaluate(
    retrieved: Mapping[str, Iterable[str]],
    relevant: Mapping[str, Iterable[str]],
    *,
    k: int = 3,
) -> Score:
    """Macro-average across labeled queries. Missing results are retrieval misses."""
    if not relevant:
        raise ValueError("Provide at least one labeled query")
    unknown = retrieved.keys() - relevant.keys()
    if unknown:
        raise ValueError(f"Missing labels for queries: {sorted(unknown)}")
    rows = [score(retrieved.get(q, ()), labels, k=k) for q, labels in relevant.items()]
    return Score(
        k,
        len(rows),
        fmean(r.hit_rate for r in rows),
        fmean(r.precision for r in rows),
        fmean(r.recall for r in rows),
        fmean(r.mrr for r in rows),
    )
