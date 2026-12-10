"""Provides experimental generation of fake PCAP packet capture data."""

from __future__ import annotations

import base64
import binascii
from io import BytesIO
from typing import Any

from .network import Network


class PCAP:
    """Experimental generator for fake PCAP packet capture files."""

    _pcap_filename = "generated-pcap.pcap"
    __tmpfile = BytesIO()

    # Custom Foo Protocol Packet
    __MESSAGE = (
        "01 01 00 08"  # Foo Base Header
        "01 02 00 00"  # Foo Message (31 Bytes)
        "00 00 12 30"
        "00 00 12 31"
        "00 00 12 32"
        "00 00 12 33"
        "00 00 12 34"
        "D7 CD EF"  # Foo flags
        "00 00 12 35"
    )

    @property
    def __global_header(self) -> str:
        return (
            "D4 C3 B2 A1"
            "02 00"  # File format major revision (i.e. pcap <2>.4)
            "04 00"  # File format minor revision (i.e. pcap 2.<4>)
            "00 00 00 00"
            "00 00 00 00"
            "FF FF 00 00"
            "01 00 00 00"
        )

    @property
    def __packet_header(self) -> str:
        # pcap packet header that must preface every packet
        return (
            "AA 77 9F 47"
            "90 A2 04 00"
            "XX XX XX XX"  # Frame Size (little endian)
            "YY YY YY YY"
        )  # Frame Size (little endian)

    @property
    def __ethernet_header(self) -> str:
        return (
            "00 00 00 00 00 00"  # Source Mac
            "00 00 00 00 00 00"  # Dest Mac
            "08 00"
        )  # Protocol (0x0800 = IP)

    @property
    def __ip_header(self) -> str:
        source_ip = Network().private_ipv4.split(".")
        source_ip_hex = "{:02X} {:02X} {:02X} {:02X}".format(*map(int, source_ip))

        dest_ip = Network().private_ipv4.split(".")
        dest_ip_hex = "{:02X} {:02X} {:02X} {:02X}".format(*map(int, dest_ip))

        return (
            "45"  # IP version and header length (multiples of 4 bytes)
            "00"
            "XX XX"  # Length - will be calculated and replaced later
            "00 00"
            "40 00 40"
            "11"  # Protocol (0x11 = UDP)
            "YY YY"  # Checksum - will be calculated and replaced later
            f"{source_ip_hex}"  # Source IP (Default: 127.0.0.1)
            f"{dest_ip_hex}"
        )  # Dest IP (Default: 127.0.0.1)

    @property
    def __udp_header(self) -> str:
        return (
            "80 01"
            "XX XX"  # Port - will be replaced later
            "YY YY"  # Length - will be calculated and replaced later
            "00 00"
        )

    def __get_byte_length(self, string1: str) -> int:
        return int(len("".join(string1.split())) / 2)

    def __write_byte_string_to_temp_file(self, bytestring: str, tempfile: BytesIO) -> None:
        bytelist = bytestring.split()
        byte_data = binascii.a2b_hex("".join(bytelist))
        tempfile.write(byte_data)

    def __write_byte_string_to_file(self, tmpfile: BytesIO, filename: str) -> dict[str, Any]:
        with open(filename, "wb") as f:
            try:
                f.write(tmpfile.getbuffer())
            except Exception:
                f.write(tmpfile.getvalue())
        encoded = base64.b64encode(tmpfile.getvalue())
        return {"attachment": {"filename": f"{filename}", "base64": encoded}}

    # Calculates and returns the IP checksum based on the given IP Header
    def __ip_checksum(self, iph: str) -> int:
        # split into bytes
        words = self.__split("".join(iph.split()), 4)
        csum = 0
        for word in words:
            csum += int(word, base=16)
        csum += csum >> 16
        csum = csum & 0xFFFF ^ 0xFFFF

        return csum

    # Splits the string into a list of tokens every n characters
    def __split(self, string1: str, n: int) -> list[str]:
        return [string1[start : start + n] for start in range(0, len(string1), n)]

    def generate(self, count: int = 1, port: int = 9600) -> dict[str, Any]:
        """Generate a PCAP file containing the given number of packets.

        Args:
            count: The number of packets to generate.
            port: The destination port to use for the generated packets.

        Returns:
            dict: A dictionary describing the generated PCAP file attachment
        """
        bytestring = ""
        ip_count = 0
        for _i in range(count):
            udp = self.__udp_header.replace("XX XX", "{0:0{1}x}".format(port, 4))
            udp_len = self.__get_byte_length(self.__MESSAGE) + self.__get_byte_length(self.__udp_header)
            udp = udp.replace("YY YY", "{0:0{1}x}".format(int(udp_len), 4))
            ip_len = udp_len + self.__get_byte_length(self.__ip_header)
            ip = self.__ip_header.replace("XX XX", "{0:0{1}x}".format(ip_len, 4))
            checksum = self.__ip_checksum(ip.replace("YY YY", "00 00"))
            ip = ip.replace("YY YY", "{0:0{1}x}".format(checksum, 4))
            ip_count += ip_len

            pcap_len = ip_count + self.__get_byte_length(self.__ethernet_header)
            hex_str = "{0:0{1}x}".format(pcap_len, 8)
            reverse_hex_str = hex_str[6:] + hex_str[4:6] + hex_str[2:4] + hex_str[:2]
            pcaph = self.__packet_header.replace("XX XX XX XX", reverse_hex_str)
            pcaph = pcaph.replace("YY YY YY YY", reverse_hex_str)

            bytestring += self.__global_header + pcaph + self.__ethernet_header + ip + udp + self.__MESSAGE
            self.__write_byte_string_to_temp_file(bytestring, self.__tmpfile)
        return self.__write_byte_string_to_file(self.__tmpfile, self._pcap_filename)
