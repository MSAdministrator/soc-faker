"""Entry point for AlienVault product data."""

from __future__ import annotations

from typing import Any


class AlienVault:
    """The AlienVault class is the entry point for AlienVault product data."""

    @property
    def USM(self) -> Any:
        """AlienVault USM object.

        Returns:
            AlienVaultUSM: An object with properties for AlienVault USM data
        """
        from .alienvaultusm import AlienVaultUSM

        return AlienVaultUSM()
