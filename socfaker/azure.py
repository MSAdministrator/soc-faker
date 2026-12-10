"""Entry point classes for generating fake Microsoft Azure data."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .azurevm import AzureVM


class Azure:
    """The Azure class is the entry point for all things Microsoft Azure.

    Returns:
        Azure: Returns an Azure object with nested properties
               like AzureVM class
    """

    @property
    def vm(self) -> AzureVM:
        """Property to access details about an Azure VM.

        Returns:
            AzureVM: Returns a AzureVM class object
        """
        from .azurevm import AzureVM

        return AzureVM()
