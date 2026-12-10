"""Builds the EventData section of a Windows event log."""

from __future__ import annotations

from typing import Any

from bs4 import BeautifulSoup


class WindowsEventData:
    """Accumulates EventData fields for a Windows event log."""

    def __init__(self) -> None:
        """Initialize an empty EventData document."""
        self.data_list: list[Any] = []
        self.soup = BeautifulSoup(features="lxml")

    @property
    def get(self) -> BeautifulSoup:
        """Return the underlying BeautifulSoup document.

        Returns:
            BeautifulSoup: The generated EventData document.
        """
        return self.soup

    def add(self, name: str, text: str) -> None:
        """Add a named EventData field with the given text.

        Args:
            name (str): The name of the field tag to create.
            text (str): The text value to assign to the field.
        """
        new_tag = self.soup.new_tag(name)
        self.soup.append(new_tag)
        new_tag.string = text
