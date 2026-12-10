"""Provides fake location data such as coordinates, cities and countries."""

from __future__ import annotations

import json
import os
from typing import Any, ClassVar, cast

from .baseclass import BaseClass


class Location(BaseClass):
    """The Location object contains information about location information.

    Returns:
        Location: Returns a Location object contain properties about location information
    """

    __location_list: ClassVar[list[Any]] = []
    __DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "locations.json"))

    def __init__(self) -> None:
        """Initialize the Location instance and select a random location."""
        super().__init__()
        if not self.__location_list:
            self.__get_locations()
        self.__location = self.random.choice(self.__location_list)

    def __get_locations(self) -> None:
        if not self.__location_list:
            with open(self.__DATA_PATH) as file:
                for item in json.load(file):
                    self.__location_list.append(item)

    @property
    def latitude(self) -> float:
        """Random Latitude coordinates.

        Returns:
            str: Returns a random latitude coordinates
        """
        return float(self.__location.get("latlng")[0])

    @property
    def longitude(self) -> float:
        """Random Longitude coordinates.

        Returns:
            str: Returns a random longitude coordinates
        """
        return float(self.__location.get("latlng")[1])

    @property
    def city(self) -> str:
        """A random city.

        Returns:
            str: Returns a random city name
        """
        return cast(str, self.__location.get("capital"))

    @property
    def continent(self) -> str:
        """A random continent.

        Returns:
            str: Returns a random continent
        """
        return cast(str, self.__location.get("region"))

    @property
    def country_code(self) -> str:
        """A random country code.

        Returns:
            str: Returns a random country code
        """
        return cast(str, self.__location.get("alpha2Code"))

    @property
    def country(self) -> str:
        """A random country.

        Returns:
            str: Returns a random country
        """
        return cast(str, self.__location.get("name"))
