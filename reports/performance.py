from __future__ import annotations

from collections import defaultdict
from typing import Iterable, List, Sequence

from .base import Report


class PerformanceReport(Report):
    name = "performance"

    def headers(self) -> List[str]:
        return ["position", "performance"]

    def generate(self, rows: Iterable[dict]) -> Sequence[Sequence[str]]:
        scores = defaultdict(list)
        for row in rows:
            position = row.get("position")
            performance = row.get("performance")
            if position is None or performance is None:
                continue
            try:
                performance_value = float(performance)
            except (TypeError, ValueError):
                continue
            scores[position].append(performance_value)

        averages = []
        for position, values in scores.items():
            avg = sum(values) / len(values)
            averages.append((position, avg))

        averages.sort(key=lambda item: (-item[1], item[0]))
        return [[position, f"{avg:.2f}"] for position, avg in averages]
