from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, List, Sequence


class Report(ABC):
    """Base class for all supported reports."""

    name: str

    @abstractmethod
    def generate(self, rows: Iterable[dict]) -> Sequence[Sequence[str]]:
        """Produce a table-like structure for tabulate output."""

    @abstractmethod
    def headers(self) -> List[str]:
        """Return column headers for the report."""
