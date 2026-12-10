"""Helpers for computing aggregate values over Azure VM metrics."""

from __future__ import annotations

from typing import Any, ClassVar

from .baseclass import BaseClass


class AzureVMMetricsProperties(BaseClass):
    """Computes derived properties (such as averages) from Azure VM metrics."""

    _image_list: ClassVar[list[Any]] = []

    def __init__(self, metrics: Any) -> None:
        """Initialize with the metrics mapping to derive properties from."""
        super().__init__()
        self.metrics = metrics

    def get_average(self) -> str | None:
        """Compute the average value across the provided metrics.

        Returns:
            str | None: Returns a formatted average string, or None if unavailable
        """
        for key, val in self.metrics.items():
            count = 0
            total = 0
            for details in val:
                if details.get("total"):
                    total += details["total"]
                    count += 1
            if total != 0 or count != 0:
                return f"{key} Average is {total / count}"
        return None
