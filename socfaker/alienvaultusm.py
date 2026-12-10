"""Properties for a generated AlienVault USM event."""

from __future__ import annotations

from typing import Any

from .alert import Alert
from .baseclass import BaseClass
from .dns import DNS
from .location import Location
from .network import Network


class AlienVaultUSM(BaseClass):
    """An AlienVaultUSM object contains properties related to a generated AlienVault USM event."""

    def __init__(self) -> None:
        """Initialize an AlienVaultUSM event with its backing data sources."""
        super().__init__()
        self.__alert = Alert()
        self.__network = Network()
        self.__dns = DNS()
        self.__dest_location = Location()
        self.__source_location = Location()

    @property
    def event_type(self) -> Any:
        """The event type."""
        return self.__alert.type

    @property
    def id(self) -> str:
        """A random event ID."""
        return str(self.uuid.uuid4())

    @property
    def description(self) -> str:
        """The event description."""
        return "This is an example event description from soc-faker"

    @property
    def severity(self) -> str:
        """The event severity label."""
        return self.__alert.severity_label

    @property
    def action(self) -> Any:
        """The event action."""
        return self.__alert.action

    @property
    def category(self) -> Any:
        """The event category."""
        return self.random.choice(["Recon", "Security"])

    @property
    def subcategory(self) -> Any:
        """The event subcategory."""
        return self.random.choice(["Microsoft-Windows-Security-Auditing", "Scanner"])

    @property
    def destination_hostname(self) -> str:
        """The destination hostname."""
        return self.__network.netbios

    @property
    def destination_fqdn(self) -> str:
        """The destination FQDN."""
        return self.__dns.name

    @property
    def destination_address(self) -> str:
        """The destination IP address."""
        return self.__network.private_ipv4

    @property
    def destination_port(self) -> int:
        """The destination port."""
        if not hasattr(self, "__priv_port"):
            self.__priv_port = self.__network.port
        return next(iter(self.__priv_port.keys()))

    @property
    def destination_port_label(self) -> str:
        """The destination port label."""
        if not hasattr(self, "__priv_port"):
            self.__priv_port = self.__network.port
        return next(iter(self.__priv_port.values()))

    @property
    def destination_asset_id(self) -> str:
        """The destination asset ID."""
        return str(self.uuid.uuid4())

    @property
    def destination_longitude(self) -> Any:
        """The destination longitude."""
        return self.__dest_location.longitude

    @property
    def destination_latitude(self) -> Any:
        """The destination latitude."""
        return self.__dest_location.latitude

    @property
    def destination_city(self) -> Any:
        """The destination city."""
        return self.__dest_location.city

    @property
    def destination_country(self) -> Any:
        """The destination country."""
        return self.__dest_location.country

    @property
    def destination_region(self) -> Any:
        """The destination region."""
        return self.__dest_location.continent

    @property
    def source_hostname(self) -> str:
        """The source hostname."""
        return self.__network.netbios

    @property
    def source_fqdn(self) -> str:
        """The source FQDN."""
        return self.__dns.name

    @property
    def source_address(self) -> str:
        """The source IP address."""
        return self.__network.ipv4

    @property
    def source_port(self) -> int:
        """The source port."""
        if not hasattr(self, "__pub_port"):
            self.__pub_port = self.__network.port
        return next(iter(self.__pub_port.keys()))

    @property
    def source_port_label(self) -> str:
        """The source port label."""
        if not hasattr(self, "__pub_port"):
            self.__pub_port = self.__network.port
        return next(iter(self.__pub_port.values()))

    @property
    def source_asset_id(self) -> str:
        """The source asset ID."""
        return str(self.uuid.uuid4())

    @property
    def source_longitude(self) -> Any:
        """The source longitude."""
        return self.__source_location.longitude

    @property
    def source_latitude(self) -> Any:
        """The source latitude."""
        return self.__source_location.latitude

    @property
    def source_city(self) -> Any:
        """The source city."""
        return self.__source_location.city

    @property
    def source_country(self) -> Any:
        """The source country."""
        return self.__source_location.country

    @property
    def source_region(self) -> Any:
        """The source region."""
        return self.__source_location.continent

    @property
    def plugin(self) -> Any:
        """The plugin name."""
        return self.random.choice(["Amazon AWS CloudTrail", "AlienVault Agent - Windows EventLog", "AlienVault NIDS"])

    @property
    def plugin_device(self) -> Any:
        """The plugin device."""
        return self.random.choice(["CloudTrail", "AlienVault Agent", "AlienVault NIDS"])

    @property
    def plugin_device_type(self) -> Any:
        """The plugin device type."""
        return self.random.choice(["Cloud Infrastructure", "Intrusion Detection", "Endpoint Security"])

    @property
    def plugin_version(self) -> Any:
        """The plugin version."""
        return self.random.choice(["0.50", "0.43", "0.14"])

    @property
    def packets_sent(self) -> Any:
        """The number of packets sent."""
        return self.random.randint(7, 2160)

    @property
    def packets_received(self) -> Any:
        """The number of packets received."""
        return self.random.randint(7, 2160)

    @property
    def packet_type(self) -> Any:
        """The packet type."""
        return self.random.choice(["log"])

    @property
    def bytes_in(self) -> int:
        """The number of bytes in."""
        from .http import HTTP

        return HTTP().bytes

    @property
    def bytes_out(self) -> int:
        """The number of bytes out."""
        from .http import HTTP

        return HTTP().bytes

    @property
    def app_display_name(self) -> Any:
        """The application display name."""
        from .application import Application

        return Application().name

    @property
    def application_protocol(self) -> str:
        """The application protocol."""
        if not hasattr(self, "__priv_protocol"):
            self.__priv_protocol = self.__network.protocol
        return next(iter(self.__priv_protocol.keys()))

    @property
    def transport_protocol(self) -> int:
        """The transport protocol."""
        if not hasattr(self, "__priv_protocol"):
            self.__priv_protocol = self.__network.protocol
        return next(iter(self.__priv_protocol.values()))
