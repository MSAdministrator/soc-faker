"""Faked data with common properties about a computer."""

from __future__ import annotations

import string
from typing import ClassVar

from .baseclass import BaseClass
from .network import Network
from .operatingsystem import OperatingSystem


class Computer(BaseClass):
    """A computer object containing common properties about a computer.

    Returns:
        Computer: An object containing common properties of a computer
    """

    _name: str | None = None
    _os: str | None = None
    __bit_shift: ClassVar[dict[str, int]] = {
        "B": 0,
        "kb": 7,
        "KB": 10,
        "mb": 17,
        "MB": 20,
        "gb": 27,
        "GB": 30,
        "TB": 40,
    }

    @property
    def architecture(self) -> str:
        """Architecture of a computer instance.

        Returns:
            str: Architecture of computer system of either x86_64 or x86
        """
        return self.random.choice(["x86_64", "x86"])  # type: ignore[no-any-return]

    @property
    def name(self) -> str:
        """The name of a comptuer.

        Returns:
            str: A random name of a computer
        """
        if not self._name:
            prefix = self.random.choice(["Desktop"] * 4 + ["Laptop"])
            self._name = "{}-{}".format(
                prefix, "".join(self.random.choice(string.ascii_uppercase + string.digits) for _ in range(7))
            )
        return self._name

    @property
    def disk(self) -> list[str]:
        """The disk size of a computer instance.

        Returns:
            list: Returns a list of B,KB,MB,GB, and TB size of a computers disk
        """
        return_list = []
        for item in ["B", "KB", "MB", "GB", "TB"]:
            return_list.append(
                f"{self.random.randint(1, 1099511627776) / float(1 << self.__bit_shift[item]):.0f}" + " " + item
            )
        return return_list

    @property
    def memory(self) -> list[str]:
        """The memory size of a computer instance.

        Returns:
            list: Returns a list of B,KB,MB,GB, and TB size of a computers memory size
        """
        return_list = []
        for item in ["B", "KB", "MB", "GB", "TB"]:
            size = self.random.randint(1, 32) * 33554432.0
            return_list.append(f"{size / float(1 << self.__bit_shift[item]):.0f}" + " " + item)
        return return_list

    @property
    def platform(self) -> str:
        """A random name of the computers platform.

        Returns:
            str: Random name of a computers platform (e.g. worksation, server, etc.)
        """
        return self.random.choice(  # type: ignore[no-any-return]
            [
                "Laptop",
                "Desktop",
                "Workstation",
                "Server",
                "Virtual Machine",
                "Container",
                "Micro-Service",
                "Droplet",
                "SaaS",
            ]
        )

    @property
    def mac_address(self) -> str:
        """A generated MAC address for a computer instance.

        Returns:
            str: A random MAC Address
        """
        return_list = []
        for _x in range(6):
            a = self.random.randint(0, 255)
            hex_value = f"{a:02x}"
            return_list.append(hex_value.upper())
        return ":".join(return_list)

    @property
    def os(self) -> str:
        """The operating system full name of the computer instance.

        Returns:
            str: A random operating system version
        """
        if not self._os:
            self._os = OperatingSystem().fullname
        return self._os

    @property
    def ipv4(self) -> str:
        """The operating system ipv4 address.

        Returns:
            str: A random operating system ipv4 address
        """
        return Network().private_ipv4
