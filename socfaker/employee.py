"""Faked data related to an employee/user."""

from __future__ import annotations

import string
from typing import ClassVar

import requests

from .baseclass import BaseClass
from .dns import DNS
from .timestamp import Timestamp


class Employee(BaseClass):
    """The Employee class generates random data related to an employee/user."""

    _first_name_list: ClassVar[list[str]] = [
        "Liam",
        "Noah",
        "William",
        "James",
        "Logan",
        "Benjamin",
        "Mason",
        "Elijah",
        "Oliver",
        "Jacob",
        "Emma",
        "Olivia",
        "Ava",
        "Isabella",
        "Sophia",
        "Mia",
        "Charlotte",
        "Amelia",
        "Evelyn",
        "Abigail",
    ]
    _last_name_list: ClassVar[list[str]] = [
        "Smith",
        "Taylor",
        "Hayes",
        "Anderson",
        "Thomas",
        "Jackson",
        "White",
        "Harris",
        "Martin",
        "Thompson",
        "Garcia",
        "Martinez",
        "Johnson",
        "Robinson",
        "Clark",
        "Rodriguez",
        "Lewis",
        "Lee",
        "Walker",
        "Hall",
        "Allen",
        "Young",
        "Hernandez",
        "Williams",
        "King",
        "Wright",
        "Lopez",
        "Hill",
        "Scott",
        "Green",
        "Adams",
        "Baker",
        "Gonzalez",
        "Nelson",
        "Jones",
        "Carter",
        "Mitchell",
        "Perez",
        "Roberts",
        "Turner",
        "Phillips",
        "Campbell",
        "Parker",
        "Evans",
        "Edwards",
        "Brown",
        "Collins",
        "Stewart",
        "Sanchez",
        "Morris",
        "Rogers",
        "Reed",
        "Cook",
        "Morgan",
        "Bell",
        "Murphy",
        "Davis",
        "Bailey",
        "Rivera",
        "Cooper",
        "Richardson",
        "Cox",
        "Howard",
        "Ward",
        "Torres",
        "Peterson",
        "Gray",
        "Miller",
        "Ramirez",
        "James",
        "Watson",
        "Brooks",
        "Kelly",
        "Sanders",
        "Price",
        "Bennett",
        "Wood",
        "Barnes",
        "Wilson",
        "Ross",
        "Henderson",
        "Coleman",
        "Jenkins",
        "Perry",
        "Powell",
        "Long",
        "Patterson",
        "Hughes",
        "Flores",
        "Moore",
        "Washington",
        "Butler",
        "Simmons",
        "Foster",
        "Gonzales",
        "Bryant",
        "Alexander",
        "Russell",
        "Griffin",
        "Diaz",
    ]
    _first_name: str | None = None
    _last_name: str | None = None
    _photo_url = "https://picsum.photos/200/300?image="

    @property
    def name(self) -> str:
        """Returns First and Last name of an employee.

        Returns:
            str: Returns a random First and Last name of an employee
        """
        return f"{self.first_name} {self.last_name}"

    @property
    def first_name(self) -> str:
        """First name of an employee.

        Returns:
            str: Returns the first name of an employee
        """
        if not self._first_name:
            self._first_name = self.random.choice(self._first_name_list)
        return self._first_name

    @property
    def last_name(self) -> str:
        """Last name of an employee.

        Returns:
            str: Returns the last name of an employee
        """
        if not self._last_name:
            self._last_name = self.random.choice(self._last_name_list)
        return self._last_name

    @property
    def username(self) -> str:
        """Username of an employee.

        Returns:
            str: Returns the username of an employee
        """
        finit = self.first_name[:1]
        return f"{finit.lower()}{self.last_name.lower()}"

    @property
    def email(self) -> str:
        """Email of an employee.

        Returns:
            str: Returns the email address of an employee
        """
        return f"{self.username}@{DNS().name}"

    @property
    def gender(self) -> str:
        """Gender of an employee.

        Returns:
            str: Returns the gender of an employee
        """
        return self.random.choice(["male", "female", "undisclosed"])  # type: ignore[no-any-return]

    @property
    def account_status(self) -> str:
        """Account status of an employee.

        Returns:
            str: Returns an employee's account status.  This is weighted towards enabled.
        """
        return self.random.choice(["Enabled"] * 9 + ["Disabled"])  # type: ignore[no-any-return]

    @property
    def ssn(self) -> str:
        """SSN of an employee.

        Returns:
            str: Returns the SSN of an employee
        """
        # Certain numbers are invalid for United States Social Security
        # Numbers. The area (first 3 digits) cannot be 666 or 900-999.
        # The group number (middle digits) cannot be 00. The serial
        # (last 4 digits) cannot be 0000.

        area = self.random.randint(1, 899)
        if area == 666:
            area += 1
        group = self.random.randint(1, 99)
        serial = self.random.randint(1, 9999)
        return f"{area:03d}-{group:02d}-{serial:04d}"

    @property
    def dob(self) -> str:
        """Date of Birth of an employee.

        Returns:
            str: Returns the date of birth (DOB) of an employee
        """
        return Timestamp().date_string()

    def __get_photo_url(self) -> str | None:
        url = f"{self._photo_url}{self.random.randint(0, 1084)}"
        if requests.get(url, timeout=30).status_code == 200:
            return url
        else:
            self.__get_photo_url()
            return None

    @property
    def photo(self) -> str | None:
        """Photo URL of an employee.

        Returns:
            str: Returns a URL of a random photo for the employee
        """
        return self.__get_photo_url()

    @property
    def user_id(self) -> str:
        """User ID of an employee.

        Returns:
            str: Returns a random user ID of an employee
        """
        lettersAndDigits = string.ascii_letters + string.digits
        randomString = "".join(self.random.choice(lettersAndDigits) for i in range(18))
        return f"00{randomString}"

    @property
    def phone_number(self) -> str:
        """Phone number of an employee.

        Returns:
            str: Returns a random phone number of an employee
        """
        first = str(self.random.randint(100, 999))
        second = str(self.random.randint(1, 888)).zfill(3)

        last = str(self.random.randint(1, 9998)).zfill(4)
        while last in ["1111", "2222", "3333", "4444", "5555", "6666", "7777", "8888"]:
            last = str(self.random.randint(1, 9998)).zfill(4)
        return f"{first}-{second}-{last}"

    @property
    def logon_timestamp(self) -> str:
        """Last logon timestamp of an employee.

        Returns:
            str: Returns a random ISO 8601 timestamp of an employee in the past
        """
        return Timestamp().in_the_past()

    @property
    def language(self) -> str:
        """The preferred employee language.

        Returns:
            str: Returns a random language of an employee
        """
        return self.random.choice(  # type: ignore[no-any-return]
            [
                "bn-BD",
                "bn-IN",
                "zh-CN",
                "zh-TW",
                "zh-HK",
                "nl-BE",
                "nl-NL",
                "en-GB",
                "en-US",
                "en-CA",
                "en-IN",
                "en-AU",
                "en-NZ",
                "fr-BE",
                "fr-CH",
                "fr-FR",
                "fr-CA",
                "de-AT",
                "de-DE",
                "de-CH",
                "it-CH",
                "it-IT",
                "pt-PT",
                "pt-BR",
                "es-ES",
                "es-MX",
                "es-AR",
                "es-CO",
                "es-CL",
                "es-US",
                "ta-IN",
                "ta-LK",
            ]
        )

    @property
    def title(self) -> str:
        """Employee title.

        Returns:
            str: Returns a random employee title
        """
        job_title = self.random.choice(
            [
                10 * ["Analyst"],
                5 * ["Supervisor"],
                3 * ["Manager"],
                2 * ["Director"],
                1 * ["CFO"],
                1 * ["CISO"],
                1 * ["CIO"],
                1 * ["CEO"],
            ]
        )
        if job_title[0] not in ["CFO", "CISO", "CIO", "CEO"]:
            return f"{self.random.choice(self.department)}, {job_title[0]}"
        return job_title[0]  # type: ignore[no-any-return]

    @property
    def department(self) -> str:
        """Employee department.

        Returns:
            str: Returns a random employee department
        """
        return self.random.choice([10 * ["SOC"], 10 * ["NOC"], 5 * ["Help Desk"], 5 * ["HR"], 4 * ["QA"]])[0]  # type: ignore[no-any-return]
