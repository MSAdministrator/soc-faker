"""Provides random User-Agent strings, downloading them on demand."""

from __future__ import annotations

import contextlib
import datetime
import json
import os
import random
from typing import Any, ClassVar, cast

import requests
from bs4 import BeautifulSoup

__USER_AGENT_URL__ = "http://www.useragentstring.com/pages/useragentstring.php?name={}"


class UserAgent:
    """The UserAgent class generates random UserAgent strings."""

    __DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "useragent" + ".json"))
    BROWSER_LIST: ClassVar[list[str]] = [
        "Firefox",
        "Internet+Explorer",
        "Opera",
        "Safari",
        "Chrome",
        "Edge",
        "Android+Webkit+Browser",
    ]

    def __init__(self, force: bool = False) -> None:
        """Initialize the UserAgent instance, downloading strings if needed.

        Args:
            force: When True, always re-download the user agent strings.
        """
        self._user_agents: dict[str, Any] = {}
        if not self.strings or self.updated >= (datetime.datetime.now() + datetime.timedelta(hours=1)).isoformat():
            self.download()
        if force:
            self.download()

    def get(self) -> str:
        """Return a random user agent string.

        Returns:
            str: A randomly selected user agent string
        """
        user_agent_list: list[Any] = []
        for _key, val in self.strings.items():
            if isinstance(val, list):
                for ua_string in val:
                    user_agent_list.append(ua_string)
        return cast(str, random.choice(user_agent_list))

    @property
    def updated(self) -> str:
        """The timestamp of the last user agent download.

        Returns:
            str: An ISO formatted timestamp of the last download
        """
        with open(self.__DATA_PATH) as json_file:
            last_updated: str = json.load(json_file)["updated"]
            return last_updated

    @updated.setter
    def updated(self, value: dict[str, Any]) -> None:
        if not os.path.exists(self.__DATA_PATH):
            try:
                os.makedirs(os.path.dirname(self.__DATA_PATH))
            except Exception as err:
                raise AssertionError("Unable to create file in {}".format("user_agent.json")) from err

        with open(self.__DATA_PATH, "w+") as f:
            f.write(json.dumps(value))

    @property
    def strings(self) -> Any:
        """The cached user agent strings loaded from disk.

        Returns:
            Any: The loaded user agent data, or False when it cannot be read
        """
        try:
            with open(self.__DATA_PATH) as f:
                return json.loads(f.read())
        except Exception:
            return False

    @strings.setter
    def strings(self, value: Any) -> None:
        self.download()

    def _download_user_agent_lists(self) -> None:
        for browser in self.BROWSER_LIST:
            try:
                with requests.Session() as s:
                    user_agent_list: list[Any] = []
                    download = s.get(__USER_AGENT_URL__.format(browser))
                    if download.status_code == 200:
                        decoded_content = download.content.decode("utf-8", errors="ignore")
                        soup = BeautifulSoup(decoded_content, "html.parser")
                        div = soup.find("div", {"id": "liste"})
                        lnk = div.findAll("a")  # type: ignore[union-attr]
                        for link in lnk:
                            with contextlib.suppress(BaseException):
                                user_agent_list.append(link.text)
                    self._user_agents[browser] = user_agent_list
            except Exception:  # noqa: S110  # best-effort download; failures are intentionally ignored
                pass

    def download(self) -> None:
        """Download the latest user agent strings and persist them to disk."""
        self._user_agents["updated"] = datetime.datetime.now().isoformat()
        self._download_user_agent_lists()
        self.updated = self._user_agents
