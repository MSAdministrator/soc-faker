"""Generate and stream logs in syslog format."""

from __future__ import annotations

import decimal
import random
import time
from collections.abc import Iterator
from threading import Thread

import pendulum

from .file import File
from .network import Network
from .url import Url
from .useragent import UserAgent


class LogStreamer(Thread):
    """The LogStreamer class will generate and stream logs in syslog format."""

    def __init__(self) -> None:
        """Initialize the LogStreamer and its backing data sources."""
        super().__init__()
        self.__log_list: list[str] = []
        self.__log_count = 0
        self.__url = Url()
        self.__file = File()

    def __wait(self, min_time: int = 100, max_time: int = 10000) -> None:
        time.sleep(float(decimal.Decimal(random.randrange(min_time, max_time)) / 1000))

    def generate(self, type: str = "clean", count: int = 10) -> list[str]:  # noqa: A002
        """Generates either clean syslogs or sprinkles ransomware communications through out the log stream.

        Args:
            type (str, optional): The type of logs to generate.  Options are ransomware or clean. Defaults to 'clean'.
            count (int, optional): How many log events are generated. Defaults to 10.

        Returns:
            list: Returns a list of syslog events
        """
        self.__wait()
        if type == "clean":
            self.__generate_clean_logs(random.randint(1, int(count)))
        elif type == "ransomware":
            self.__generate_ransomware_logs(random.randint(1, int(count)))
        return self.__log_list

    def __generate_clean_logs(self, count: int) -> None:
        for _ in range(int(count)):
            self.__generate_outbound_log()
            self.__wait(100, 500)

    def __generate_ransomware_logs(self, count: int) -> None:
        for _ in range(int(count)):
            self.__generate_outbound_log(
                method="GET",
                extension=random.choice(["exe", "zip", "xlsx", "docx", "docm", "xlsm"]),
                response_code="200",
                referrer="-",
            )
        self.__wait(10000, 30000)
        for _ in range(random.randint(2, 5)):
            self.__generate_outbound_log(method="POST", response_code="200", referrer="-")
            self.__wait(100, 300)
            self.__generate_clean_logs(random.randint(5, 15))
            self.__wait(100, 1000)
        self.__wait()
        for _ in range(int(count)):
            self.__generate_outbound_log(method="POST", referrer="-")
            self.__wait(100, 5000)

    def __get_method(self) -> str:
        return random.choice(["GET"] * 10 + ["POST"] * 5 + ["HEAD"])

    def __get_web_extension(self, method: str | None) -> str | None:
        if method == "POST":
            return random.choice(["php"] * 10 + ["asp", "exe"])
        else:
            return random.choice(["html", "htm", "gif", "php", "jpg", "png", None])

    def __get_private_ip(self) -> str:
        return Network().private_ipv4

    def __get_public_ip(self) -> str:
        return Network().ipv4

    def __get_full_path(self, method: str | None = None, extension: str | None = None) -> str:
        if not extension:
            extension = self.__get_web_extension(method)
        file_name = self.__file.name.rsplit(".", 1)[0]
        file_name = f"{file_name}.{extension}"
        return f"/{self.__url.netloc}/{file_name}"

    def __generate_outbound_log(
        self,
        method: str | None = None,
        extension: str | None = None,
        response_code: str | None = None,
        referrer: str | None = None,
    ) -> None:
        if not method:
            method = self.__get_method()
        if not extension:
            extension = self.__get_web_extension(method)
        if not response_code:
            response_code = random.choice(["200"] * 10 + ["404"] * 8 + ["401"] * 2 + ["302"] * 1)

        # milliseconds
        duration = f"{random.randint(10000, 60000)}" if response_code == "200" else f"{random.randint(100, 12000)}"

        if not referrer:
            # make fake referrer
            referrer = Url().url if random.randint(0, 3) == 0 else "-"

        log = f"""{pendulum.now().to_iso8601_string()} {self.__get_private_ip()} => {self.__get_public_ip()} {method} {self.__get_full_path(method=method, extension=extension)} {response_code} {duration} {referrer} \"{UserAgent().get()}\""""
        # yield log
        print(log)
        self.__log_list.append(log)
        self.__log_count += 1

    def __generate_inbound_log(
        self,
        method: str | None = None,
        extension: str | None = None,
        response_code: str | None = None,
        referrer: str | None = None,
    ) -> Iterator[str]:
        if not method:
            method = self.__get_method()
        if not extension:
            extension = self.__get_web_extension(method)
        if not response_code:
            response_code = random.choice(["200"] * 10 + ["404"] * 8 + ["401"] * 2 + ["302"] * 1)

        # milliseconds
        duration = f"{random.randint(10000, 60000)}" if response_code == "200" else f"{random.randint(100, 12000)}"

        if not referrer:
            # make fake referrer
            referrer = Url().url if random.randint(0, 3) == 0 else "-"

        log = f"""{pendulum.now().to_iso8601_string()} {self.__get_public_ip()} => {self.__get_private_ip()} {method} {self.__get_full_path(method=method, extension=extension)} {response_code} {duration} {referrer} \"{UserAgent().get()}\""""

        yield log
        self.__log_list.append(log)
        self.__log_count += 1
