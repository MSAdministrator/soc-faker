"""Faked data for a random (non-specific) application."""

from __future__ import annotations

from .baseclass import BaseClass
from .timestamp import Timestamp


class Application(BaseClass):
    """Application object with properties for a random (non-specific) application."""

    @property
    def status(self) -> str:
        """Returns the application status.

        Returns:
            str: Returns the application status of
                 Active, Inactive, or Legacy
        """
        return self.random.choice(["Active", "Inactive", "Legacy"])  # type: ignore[no-any-return]

    @property
    def account_status(self) -> str:
        """A random account status for the application.

        Returns:
            str: Returns whether an account is enabled or
                 disabled for an application
        """
        return self.random.choice(["Enabled"] * 9 + ["Disabled"])  # type: ignore[no-any-return]

    @property
    def name(self) -> str:
        """The name of an application.

        Returns:
            str: Returns a random application name based on common
                 applications used in enterprises
        """
        return self.random.choice(  # type: ignore[no-any-return]
            [
                "DropBox",
                "Office 365",
                "GSuite",
                "JIRA",
                "ZenDesk",
                "GitHub",
                "Swimlane",
                "Microsoft Azure",
                "Amazon Web Services",
                "Carbon Black",
                "Salesforce",
                "ServiceNow",
                "Slack",
                "Splunk",
                "Zoom",
                "ZScaler",
            ]
        )

    @property
    def logon_timestamp(self) -> str:
        """Logon timestamp of a user/service for an applicaiton.

        Returns:
            str: Returns an ISO 8601 timestamp in the past
        """
        return Timestamp().in_the_past()
