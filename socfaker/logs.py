"""Entry point for generating different log standards."""

from __future__ import annotations

from typing import Any


class Logs:
    """The main entry point to generate different log standards."""

    def syslog(self, type: str = "ransomware", count: int = 1) -> list[Any]:  # noqa: A002
        """The syslog method generates random syslog messages based on the type and count requested.

        Args:
            type (str, optional): Generates random syslog files with ransomware traffic added randomly. Defaults to 'ransomware'.
            count (int, optional): The number of logs to generate. Defaults to 10.

        Returns:
            list: Returns a list of generated syslogs
        """
        from .logstreamer import LogStreamer

        return LogStreamer().generate(type=type, count=count)

    @property
    def windows(self) -> Any:
        """The windows property gives you access to logs related to windows operating systems.

        Returns:
            Windows: Returns a Windows object containing properties for different log types and formats
        """
        from .windows import Windows

        return Windows()
