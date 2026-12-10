"""Provides access to a list of fake words."""

from __future__ import annotations

import os


class Words:
    """Loads and exposes a list of words for generating fake strings."""

    __DATA_PATH: str = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "words" + ".txt"))
    __WORD_LIST: list[str] | None = None
    __URL: str = "https://random-word-api.herokuapp.com/all?key={my_api_key}"
    # 'https://raw.githubusercontent.com/elasticdog/genhost/master/wordlist'
    __API_KEY: str | None = None

    def get(self) -> list[str] | None:
        """Return the list of words, loading it from disk on first access.

        Returns:
            list[str] | None: The list of available words.
        """
        word_list: list[str] = []
        if not self.__WORD_LIST:
            with open(self.__DATA_PATH) as wordlist:
                for line in wordlist:
                    if line:
                        word_list.append(line.strip("\n"))
                self.__WORD_LIST = word_list
        return self.__WORD_LIST
