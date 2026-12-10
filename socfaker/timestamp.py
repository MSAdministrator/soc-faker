"""Generate fake timestamps in the past, present, and future."""

from __future__ import annotations

import pendulum

from .baseclass import BaseClass


class Timestamp(BaseClass):
    """The Timestamp Class provides methods to generate timestamps."""

    def in_the_past_pendulum_object(
        self,
        years: int = 0,
        months: int | None = None,
        days: int | None = None,
        hours: int | None = None,
        minutes: int | None = None,
        seconds: int | None = None,
    ) -> pendulum.DateTime:
        """Generate a pendulum datetime in the past.

        Args:
            years: The number of years to subtract from the current time.
            months: The number of months to subtract. Defaults to random.randint(0, 3).
            days: The number of days to subtract. Defaults to random.randint(1, 15).
            hours: The number of hours to subtract. Defaults to random.randint(1, 24).
            minutes: The number of minutes to subtract. Defaults to random.randint(1, 60).
            seconds: The number of seconds to subtract. Defaults to random.randint(1, 60).

        Returns:
            pendulum.DateTime: A pendulum datetime object in the past.
        """
        if months is None:
            months = self.random.randint(0, 3)
        if days is None:
            days = self.random.randint(1, 15)
        if hours is None:
            hours = self.random.randint(1, 24)
        if minutes is None:
            minutes = self.random.randint(1, 60)
        if seconds is None:
            seconds = self.random.randint(1, 60)
        return pendulum.now().subtract(
            years=years, months=months, days=days, hours=hours, minutes=minutes, seconds=seconds
        )

    def in_the_past(
        self,
        years: int = 0,
        months: int | None = None,
        days: int | None = None,
        hours: int | None = None,
        minutes: int | None = None,
        seconds: int | None = None,
    ) -> str:
        """Generates a timestamp in the past.

        Args:
            years (int, optional): The number of years to subtract from the current time. Defaults to 0.
            months (int, optional): The number of months to subtract from the current time. Defaults to random.randint(0,3).
            days (int, optional): The number of days to subtract from the current time. Defaults to random.randint(1,15).
            hours (int, optional): The number of hours to subtract from the current time. Defaults to random.randint(1,24).
            minutes (int, optional): The number of minutes to subtract from the current time. Defaults to random.randint(1,60).
            seconds (int, optional): The number of seconds to subtract from the current time. Defaults to random.randint(1,60).

        Returns:
            str: Returns an ISO 8601 timestamp string
        """
        if months is None:
            months = self.random.randint(0, 3)
        if days is None:
            days = self.random.randint(1, 15)
        if hours is None:
            hours = self.random.randint(1, 24)
        if minutes is None:
            minutes = self.random.randint(1, 60)
        if seconds is None:
            seconds = self.random.randint(1, 60)
        return (
            pendulum.now()
            .subtract(years=years, months=months, days=days, hours=hours, minutes=minutes, seconds=seconds)
            .to_iso8601_string()
        )

    def in_the_future(
        self,
        years: int = 0,
        months: int | None = None,
        days: int | None = None,
        hours: int | None = None,
        minutes: int | None = None,
        seconds: int | None = None,
    ) -> str:
        """Generates a timestamp in the future.

        Args:
            years (int, optional): The number of years to add from the current time. Defaults to 0.
            months (int, optional): The number of months to add from the current time. Defaults to random.randint(0,3).
            days (int, optional): The number of days to add from the current time. Defaults to random.randint(1,15).
            hours (int, optional): The number of hours to add from the current time. Defaults to random.randint(1,24).
            minutes (int, optional): The number of minutes to add from the current time. Defaults to random.randint(1,60).
            seconds (int, optional): The number of seconds to add from the current time. Defaults to random.randint(1,60).

        Returns:
            str: Returns an ISO 8601 timestamp string
        """
        if months is None:
            months = self.random.randint(0, 3)
        if days is None:
            days = self.random.randint(1, 15)
        if hours is None:
            hours = self.random.randint(1, 24)
        if minutes is None:
            minutes = self.random.randint(1, 60)
        if seconds is None:
            seconds = self.random.randint(1, 60)
        return (
            pendulum.now()
            .add(years=years, months=months, days=days, hours=hours, minutes=minutes, seconds=seconds)
            .to_iso8601_string()
        )

    @property
    def current(self) -> str:
        """The current timestamp.

        Returns:
            str: Returns the current timestamp in ISO 8601 format
        """
        return pendulum.now().to_iso8601_string()

    def date_string(
        self,
        years: int | None = None,
        months: int | None = None,
        days: int | None = None,
    ) -> str:
        """Returns a date string.

        Args:
            years (int, optional): The number of years subtracted from the current time. Defaults to random.randint(18,85).
            months (int, optional): The number of months subtracted from the current time. Defaults to random.randint(1,12).
            days (int, optional): The number of days subtracted from the current time. Defaults to random.randint(1,365).

        Returns:
            str: An date string for the generated timestamp
        """
        if years is None:
            years = self.random.randint(18, 85)
        if months is None:
            months = self.random.randint(1, 12)
        if days is None:
            days = self.random.randint(1, 365)
        return pendulum.now().subtract(years=years, months=months, days=days).to_date_string()
