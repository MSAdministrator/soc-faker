"""Create random formatted eml files."""

from __future__ import annotations

import os
from typing import Any, ClassVar

from lorem_text import lorem

from .agent import Agent
from .baseclass import BaseClass
from .dns import DNS
from .employee import Employee
from .network import Network
from .timestamp import Timestamp
from .words import Words


class Email(BaseClass):
    """The Email class is designed to create random formatted eml files.

    Returns:
        Email: A Email object containing properties related to a generated eml file.
    """

    __name_list: ClassVar[list[str]] = ["IBM Domino Release 9.0.1FP9", "Postfix", "localhost"]

    __X_HEADER_DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "email_x_headers" + ".txt"))
    __MALICIOUS_URLS = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "malicious_urls" + ".txt"))
    __MALICIOUS_DOMAINS = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "malicious_domains" + ".txt"))
    __MALICIOUS_IPS = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "malicious_ips" + ".txt"))
    __MALICIOUS_HASHES = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "malicious_hashes" + ".txt"))
    __X_HEADER_LIST: list[str] = []  # noqa: RUF012
    __TO_ADDRESS: str | None = None
    __FROM_ADDRESS: str | None = None

    def __read_from_file(self, path: str) -> list[str]:
        with open(path) as x:
            return x.readlines()

    def __get_received_from_section(self) -> str:
        esmtp = f" with ESMTP id {Agent().id}\n"
        date = Timestamp().in_the_past_pendulum_object().to_rfc2822_string()
        header = f"""Received: from {DNS().name} ([{Network().ipv4}])
            by {DNS().name} ({self.random.choice(self.__name_list)})"""
        if self.random.choice([True, False]):
            header += f"{self.random.choice([esmtp, ''])}"
        if self.random.choice([True, False]):
            header += f"\n{self.random.choice([date, ''])}"
        if header.endswith("\n"):
            header += header.rstrip()
        return header

    @property
    def received_from(self) -> str:
        """The email `Received:` header chain."""
        header_string = ""
        for _i in range(self.random.randint(1, 4)):
            if header_string:
                header_string += "\n"
            temp = self.__get_received_from_section()
            if self.random.choice([True, False]):
                if not self.__FROM_ADDRESS:
                    temp += f"\nfor <{Employee().email}>;"
                else:
                    temp += f"\nfor <{self.__FROM_ADDRESS}>;"
                temp += f"\n{Timestamp().in_the_past_pendulum_object().to_rfc2822_string()}"
            header_string += temp
        return header_string

    @property
    def x_headers(self) -> str:
        """The email X-headers."""
        return_string = "\n"
        if not self.__X_HEADER_LIST:
            self.__X_HEADER_LIST = self.__read_from_file(self.__X_HEADER_DATA_PATH)
        for _i in range(self.random.randint(1, 5)):
            return_string += self.random.choice(self.__X_HEADER_LIST)
        return return_string.strip()

    @property
    def date(self) -> str:
        """The email `Date:` header."""
        return f"Date: {Timestamp().in_the_past_pendulum_object().to_rfc2822_string()}"

    @property
    def to_address(self) -> Any:
        """The email `To:` address."""
        if not self.__TO_ADDRESS:
            self.__TO_ADDRESS = Employee().email
        return self.__TO_ADDRESS

    @property
    def from_address(self) -> Any:
        """The email `From:` address."""
        if not self.__FROM_ADDRESS:
            self.__FROM_ADDRESS = Employee().email
        return self.__FROM_ADDRESS

    @property
    def subject(self) -> str:
        """The email `Subject:` header."""
        subject_string = []
        for _i in range(self.random.randint(1, 7)):
            subject_string.append(self.random.choice(Words().get()))
        return "Subject: " + " ".join(subject_string).title()

    @property
    def message_id(self) -> str:
        """The email `Message-ID:` header."""
        string = "".join([self.random.choice("0123456789ABCDEF") for x in range(32)])
        return f"Message-ID: <{string}@127.0.0.1>"

    @property
    def x_mailer(self) -> str:
        """The email `X-Mailer:` header."""
        return "X-Mailer: Outlook"

    @property
    def in_reply_to(self) -> str:
        """The email `In-Reply-To:` header."""
        string = "".join([self.random.choice("0123456789ABCDEF") for x in range(32)])
        return f"In-Reply-To: <{string}@{DNS().name}>"

    @property
    def body(self) -> str:
        """The email body."""
        body_string = "Content-Type: text/plain; charset=utf-8\n"
        body_string += "Content-Transfer-Encoding: quoted-printable\n\n"
        for _i in range(self.random.randint(1, 6)):
            body_string += lorem.sentence()
        if self.random.choice([True, False]):
            body_string += f"\n\nClick Here: {self.random.choice(self.__read_from_file(self.__MALICIOUS_URLS))}"
        if self.random.choice([True, False]):
            body_string += (
                f"\nCheck this domain out: {self.random.choice(self.__read_from_file(self.__MALICIOUS_DOMAINS))}"
            )
        if self.random.choice([True, False]):
            body_string += f"\nMy IP address is {self.random.choice(self.__read_from_file(self.__MALICIOUS_IPS))}"
        if self.random.choice([True, False]):
            body_string += f"\n\n {self.random.choice(self.__read_from_file(self.__MALICIOUS_HASHES))}"
        return body_string

    @property
    def email(self) -> str:
        """The fully assembled eml file."""
        email_string = ""
        email_string += self.received_from
        email_string += f"\n{self.x_headers}"
        email_string += f"\n{self.date}"
        email_string += f"\nFrom: {self.from_address}"
        email_string += f"\nTo: {self.to_address}"
        email_string += f"\n{self.subject}"
        email_string += f"\n{self.message_id}"
        email_string += f"\n{self.x_mailer}"
        email_string += f"\n{self.in_reply_to}"
        email_string += f"\n{self.body}"
        return email_string
