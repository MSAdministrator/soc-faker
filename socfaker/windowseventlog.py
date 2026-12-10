"""Generate fake Windows event logs from bundled templates."""

from __future__ import annotations

import fnmatch
import os
import random
from typing import Any, ClassVar

import xmltodict
from bs4 import BeautifulSoup

from .computer import Computer
from .markdowntable import MarkdownTable
from .windowseventdata import WindowsEventData
from .windowseventsystem import WindowsEventSystem


class WindowsEventLog:
    """Generate fake Windows event logs as XML or JSON."""

    __DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "windows-event"))
    __PROVIDER_LIST_PATH = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "data", "windows-providers" + ".txt")
    )
    __file_directory: ClassVar[list[str]] = []
    __provider_list: ClassVar[list[str]] = []

    def __init__(self, json: bool = False) -> None:
        """Initialize the event log generator.

        Args:
            json (bool, optional): Whether to return data as JSON instead of XML. Defaults to False.
        """
        self.json = json

    def get(self, count: int = 1, computer_name: str | None = None, os_version: str = "Windows") -> list[Any]:
        """Generate a list of fake Windows event logs.

        Args:
            count (int, optional): The number of logs to generate. Defaults to 1.
            computer_name (str, optional): A computer name to use when generating logs. Defaults to None.
            os_version (str, optional): The Operating System version to use when generating logs. Defaults to 'Windows'.

        Returns:
            list: A list of generated Windows event logs.
        """
        return_list = []
        os_version = self.__check_os_type(os_version)
        if not computer_name:
            computer_name = Computer().name
        if not self.__file_directory:
            self.__get_file_list()
        if not self.__provider_list:
            self.__get_windows_providers()
        md_count = 0
        shuffled = random.sample(self.__file_directory, len(self.__file_directory))
        for md_file in shuffled:
            if md_count == count:
                break
            self.soup = BeautifulSoup(features="xml")
            self.soup.append(self.soup.new_tag("Event"))
            self.markdown = MarkdownTable(md_file)

            system = WindowsEventSystem(
                random.choice(self.__provider_list),
                os.path.basename(md_file).split("-")[1].strip(".md"),
                os_version,
                computer_name,
            )
            self.soup.Event.append(self.soup.new_tag("System"))  # type: ignore[union-attr]
            self.soup.Event.System.append(system.get)  # type: ignore[union-attr]

            data = WindowsEventData()
            for rows in self.markdown.rows():
                if rows and "Sample Value" in rows:
                    data.add(rows["Field Name"], rows.get("Sample Value", " "))

            self.soup.Event.append(self.soup.new_tag("EventData"))  # type: ignore[union-attr]
            self.soup.Event.EventData.append(data.get)  # type: ignore[union-attr]

            if self.json:
                soup_string = self.soup.prettify()
                return_dict = xmltodict.parse(soup_string.strip())
                return_list.append(return_dict)
            else:
                return_list.append(self.soup.prettify())
            md_count += 1  # noqa: SIM113
        return return_list

    def __get_windows_providers(self) -> None:
        self.__provider_list = []  # type: ignore[misc]
        f = open(self.__PROVIDER_LIST_PATH)  # noqa: SIM115
        for x in f:
            self.__provider_list.append(x.strip())

    def __check_os_type(self, os_version: str) -> str:
        if os_version in ["Windows Server 2008", "Windows Vista"]:
            return "0"
        elif os_version in ["Windows Server 2012 R2", "Windows 8.1"]:
            return "1"
        elif os_version in ["Windows 10"]:
            return "2"
        else:
            return str(random.randint(0, 2))

    def __get_file_list(self) -> None:
        for root, _dirnames, filenames in os.walk(self.__DATA_PATH):
            for filename in fnmatch.filter(filenames, "*.md"):
                self.__file_directory.append(os.path.abspath(os.path.join(root, filename)))
