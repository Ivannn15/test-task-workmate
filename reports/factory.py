from __future__ import annotations

from typing import Dict, Type

from .base import Report
from .performance import PerformanceReport


def available_reports() -> Dict[str, Type[Report]]:
    return {PerformanceReport.name: PerformanceReport}


def create_report(name: str) -> Report:
    reports = available_reports()
    if name not in reports:
        raise ValueError(f"Unsupported report type: {name}")
    return reports[name]()
