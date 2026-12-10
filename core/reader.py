from pathlib import Path
from scapy.plist import PacketList
from scapy.packet import Packet
from scapy.all import rdpcap
from scapy.utils import PcapReader

from core.constants import SUPPORTED_PCAP_EXTENSIONS
from collections.abc import Iterator


def stream_pcap(path: str) -> Iterator[Packet]:
    p = validate_pcap_path(path)

    with PcapReader(str(p)) as reader:
        yield from reader

def get_pcap_size(path: str) -> int:
    p = validate_pcap_path(path)
    return p.stat().st_size


def import_pcap_mem(path: str) -> PacketList:
    p = validate_pcap_path(path)
    return rdpcap(str(p))

def validate_pcap_path(path:str) -> Path:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if p.is_dir():
        raise IsADirectoryError(f"Expected a file, got a directory: {path}")

    if p.suffix.lower() not in SUPPORTED_PCAP_EXTENSIONS:
        raise ValueError(f"Unsupported file extension: {p.suffix}")
    
    return p
