"""The main entrypoint module exposing the SocFaker facade."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .agent import Agent
    from .alert import Alert
    from .application import Application
    from .cloud import Cloud
    from .computer import Computer
    from .container import Container
    from .dns import DNS
    from .email import Email
    from .employee import Employee
    from .file import File
    from .http import HTTP
    from .location import Location
    from .logs import Logs
    from .network import Network
    from .operatingsystem import OperatingSystem
    from .organization import Organization
    from .process import Process
    from .products import Products
    from .registry import Registry
    from .timestamp import Timestamp
    from .url import Url
    from .vulnerability import Vulnerability
    from .words import Words


class SocFaker:
    """The main and only entrypoint for soc-faker.

    The SocFaker class contains multiple nested properties, objects, methods, etc. to access
    and generate fake data related to security operation teams, security analysts, and any one else
    needing fake data.
    """

    @property
    def agent(self) -> Agent:
        """Access generated data related to an endpoint agent.

        Returns:
            Agent: Returns an object with properties related to an endpoint agent
        """
        from .agent import Agent

        return Agent()

    @property
    def alert(self) -> Alert:
        """Alert or Detection properties.

        Returns:
            Alert: Returns an object with properties about a alert or detection
        """
        from .alert import Alert

        return Alert()

    @property
    def application(self) -> Application:
        """Generated data related to a application.

        Returns:
            Application: Returns an object with properties about an application
        """
        from .application import Application

        return Application()

    @property
    def cloud(self) -> Cloud:
        """Generated data related to cloud infrastructure.

        Returns:
            Cloud: Returns an object with properties about cloud infrastructure
        """
        from .cloud import Cloud

        return Cloud()

    @property
    def computer(self) -> Computer:
        """Generated data about a computer system.

        Returns:
            Computer: Returns an object with properties about a computer system
        """
        from .computer import Computer

        return Computer()

    @property
    def container(self) -> Container:
        """Generated data about a container.

        Returns:
            Container: Returns an object with properties about a container
        """
        from .container import Container

        return Container()

    @property
    def dns(self) -> DNS:
        """DNS Information.

        Returns:
            DNS: Returns an object with properties about DNS request, response, etc.
        """
        from .dns import DNS

        return DNS()

    @property
    def email(self) -> Email:
        """An email object.

        Returns:
            Email: Returns an object with properties about a fake email
        """
        from .email import Email

        return Email()

    @property
    def employee(self) -> Employee:
        """An employee object.

        Returns:
            Employee: Returns an object with properties about a fake employee
        """
        from .employee import Employee

        return Employee()

    @property
    def file(self) -> File:
        """A file object.

        Returns:
            File: Returns an object with properties about a fake file object
        """
        from .file import File

        return File()

    @property
    def http(self) -> HTTP:
        """Data related to HTTP requests and responses.

        Returns:
            HTTP: Returns an object with properties about HTTP requests and responses
        """
        from .http import HTTP

        return HTTP()

    @property
    def location(self) -> Location:
        """Fake location data.

        Returns:
            Location: Returns an object with properties containing location information
        """
        from .location import Location

        return Location()

    @property
    def logs(self) -> Logs:
        """Access generated logs of different types.

        Returns:
            Logs: Returns an object with properties and methods to generate fake logs
        """
        from .logs import Logs

        return Logs()

    @property
    def network(self) -> Network:
        """Access common generated network information.

        Returns:
            Network: Returns an object with properties containing general
            or common network information
        """
        from .network import Network

        return Network()

    @property
    def operating_system(self) -> OperatingSystem:
        """Fake operating system information.

        Returns:
            OperatingSystem: Returns an object with properties containing
            Operating System information
        """
        from .operatingsystem import OperatingSystem

        return OperatingSystem()

    @property
    def organization(self) -> Organization:
        """Fake organization information.

        Returns:
            Organization: Returns an object with properties containing common
            organization information
        """
        from .organization import Organization

        return Organization()

    def pcap(self, count: int = 1) -> Any:
        """Fake PCAP file is generated.

        NOTE: This is still expiremental and would love any assistance
        anyone can give to make this work effectively every time

        Args:
            count (int, optional): The number of packets to generate. Defaults to 1.

        Returns:
            PCAP: Returns generated PCAP file
        """
        from .pcap import PCAP

        return PCAP().generate(count=count)

    @property
    def process(self) -> Process:
        """Fake process information.

        Returns:
            Process: Returns an object with properties containing common
            process information
        """
        from .process import Process

        return Process()

    @property
    def products(self) -> Products:
        """Access additional properties and methods to generate security related product data.

        Returns:
            Products: Returns a Products object which is used to access
            product specific generated data
        """
        from .products import Products

        return Products()

    @property
    def registry(self) -> Registry:
        """Fake registry information.

        Returns:
            Registry: Returns an object with properties containing
            common Windows registry information
        """
        from .registry import Registry

        return Registry()

    @property
    def timestamp(self) -> Timestamp:
        """Fake timestamp information.

        Returns:
            Timestamp: Returns an object with methods to generate fake
            timestamps
        """
        from .timestamp import Timestamp

        return Timestamp()

    @property
    def url(self) -> Url:
        """Fake url.

        Returns:
            Url: Returns an object with methods to generate fake urls
        """
        from .url import Url

        return Url()

    @property
    def user_agent(self) -> Any:
        """Fake user agent information.

        Returns:
            UserAgent: Returns an object with methods to generate fake
            user agent strings
        """
        from .useragent import UserAgent

        return UserAgent().get()

    def vulnerability(
        self,
        host_count: int = 1,
        critical: int = 1,
        high: int = 1,
        medium: int = 1,
        low: int = 1,
        informational: int = 1,
    ) -> Vulnerability:
        """Generate fake vulnerability information.

        Args:
            host_count (int, optional): The number of hosts to include when
                                        generating vulnerability data. Defaults to 1.
            critical (int, optional): The number of critical vulnerabilities to add. Defaults to 1.
            high (int, optional): The number of high vulnerabilities to add. Defaults to 1.
            medium (int, optional): The number of medium vulnerabilities to add. Defaults to 1.
            low (int, optional): The number of low vulnerabilities to add. Defaults to 1.
            informational (int, optional): The number of informational vulnerabilities to add.
                                           Defaults to 1.

        Returns:
            Vulnerability: Returns an object containing properties and methods to generate fake
            vulnerability related information.
        """
        from .vulnerability import Vulnerability

        return Vulnerability(
            host_count=host_count, critical=critical, high=high, medium=medium, low=low, informational=informational
        )

    @property
    def words(self) -> Words:
        """Used to create fake words or strings.

        Returns:
            Words: Returns an object with methods to generate fake words and strings
        """
        from .words import Words

        return Words()
