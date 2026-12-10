"""Parse a Markdown table file into column and row data."""

from __future__ import annotations

import collections
import re
from typing import Any, cast


class MarkdownTable:
    """Reads a Markdown table from a file and exposes its columns and rows."""

    def __init__(self, file_path: str) -> None:
        """Load and parse the Markdown table at the given file path.

        Args:
            file_path: Path to the Markdown file to read.
        """
        try:
            # Text mode with an explicit encoding: universal newlines fold
            # CRLF to LF so the table regex matches on every platform.
            with open(file_path, encoding="utf-8") as input_file:
                self.input_file = input_file.read()
        except Exception as err:
            raise AssertionError("Unable to open the provided file path") from err

        self.row_list: list[Any] = []
        self.column_list = self.columns()
        self.column_dict: collections.OrderedDict[Any, Any] = collections.OrderedDict()

    def columns(self) -> list[str] | None:
        """Return the column headers parsed from the table.

        Returns:
            list[str] | None: The column names, or None if no header row is found.
        """
        column_list = []
        for line in re.findall("\\|[^\n]+\\|\n", self.input_file):
            if line:  # TODO: Add logic to determine if this is the true header row
                result = [x.strip() for x in line.split("|")]
                for column in result:
                    if column:
                        column_list.append(column)
            return column_list
        return None

    def rows(self) -> list[collections.OrderedDict[str, str]]:
        """Return the data rows parsed from the table.

        Returns:
            list[collections.OrderedDict[str, str]]: The table rows keyed by column name.
        """
        return_list = []
        column_list = cast("list[str]", self.column_list)
        for row_count, line in enumerate(re.findall("\\|[^\n]+\\|\n", self.input_file)):
            if line and row_count >= 2:  # TODO: Add logic to determine if this is the true header row
                return_dict: collections.OrderedDict[str, str] = collections.OrderedDict()
                column_count = len(column_list)
                result = [x.strip() for x in line.split("|")]
                count = 0
                for column in result:
                    if column and count < column_count:
                        return_dict.update({column_list[count]: column})
                        count += 1
                return_list.append(return_dict)
        return return_list
