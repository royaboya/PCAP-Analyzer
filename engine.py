from scapy.all import rdpcap
from scapy.all import PcapReader
from scapy.all import PacketList

from pathlib import Path


class PacketEngine:
    def __init__(self):
        # need to define what kinds of fields to expect
        pass


# store IP Addresses
# class for each ip address and its protocols?


def import_pcap(path: str) -> PacketList:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if p.is_dir():
        raise IsADirectoryError(f"Expected a file, got a directory: {path}")

    if p.suffix.lower() not in {".pcap", ".pcapng"}:
        raise ValueError(f"Unsupported file extension: {p.suffix}")

    return rdpcap(path)


def extract_fields(pkt: PacketList):
    pass


if __name__ == "__main__":
    test_pcap = import_pcap("./example_pcaps/http_witp_jpegs.cap")
