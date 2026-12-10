"""Provides fake URL data such as schemes, paths, queries and full URLs."""

from __future__ import annotations

import os
from typing import ClassVar

from .baseclass import BaseClass
from .computer import Computer
from .dns import DNS
from .employee import Employee


class Url(BaseClass):
    """Generates fake URLs and their component parts."""

    # Formats were borrowed from Faker python package
    # https://github.com/joke2k/faker/blob/ced876f8dfd951c4e6fdbc7188f222bac1b235b2/faker/providers/internet/__init__.py

    __DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "uri" + ".txt"))
    __uri_data: ClassVar[list[str]] = []
    __netloc: str | None = None

    def __init__(self) -> None:
        """Initialize the Url instance and load URI path data."""
        super().__init__()
        self.__get_data()

    def __get_data(self) -> None:
        if not self.__uri_data:
            with open(self.__DATA_PATH) as file:
                for item in file.readlines():
                    self.__uri_data.append(item.strip())

    @property
    def scheme(self) -> str:
        """A random URL scheme.

        Returns:
            str: A random scheme such as http, https, ftp or sftp
        """
        return self.random.choice(["http", "https", "ftp", "sftp"])  # type: ignore[no-any-return]

    @property
    def netloc(self) -> str:
        """A random network location portion of a URL.

        Returns:
            str: A random network location including domain, port, path and query
        """
        if not self.__netloc:
            self.__netloc = "{www}{domain}:{port}/{path}{params}/{query}".format(
                www=self.random.choice(["www.", ""]),
                domain=DNS().name,
                path=self.path,
                params=self.params,
                query=self.query,
                port=self.port,
            )
        return self.__netloc

    @property
    def path(self) -> str:
        """A random URL path.

        Returns:
            str: A random path selected from the URI data file
        """
        return self.random.choice(self.__uri_data)  # type: ignore[no-any-return]

    @property
    def params(self) -> str:
        """A random URL parameter segment.

        Returns:
            str: A random parameter segment prefixed with a semicolon
        """
        return ";" + self.random.choice(["id", "name", "ids", "type"])  # type: ignore[no-any-return]

    @property
    def query(self) -> str:
        """A random URL query string.

        Returns:
            str: A random query string prefixed with a question mark
        """
        query_list = []
        for i in range(self.random.randint(1, 3)):
            if i == 1:
                query_list.append(f"id={self.uuid.uuid4()!s}")
            if i == 2:
                query_list.append(f"name={Employee().name}")
            if i == 3:
                query_list.append(f"os={Computer().os}")
        return "?" + "&".join(list(query_list))

    @property
    def port(self) -> str:
        """A random URL port.

        Returns:
            str: A random port of either 80 or 443
        """
        return self.random.choice(["80", "443"])  # type: ignore[no-any-return]

    @property
    def url(self) -> str:
        """A randomly generated full URL.

        Returns:
            str: A random URL combining a scheme and network location
        """
        return self.scheme + "://" + self.netloc
