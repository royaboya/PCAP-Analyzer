from pathlib import Path
from scapy.plist import PacketList
from scapy.all import rdpcap


def stream_pcap():
    pass

def get_pcap_size():
    pass

def read_pcap(mode:str):
    pass

def validate_pcap_path(path:str) -> PacketList:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if p.is_dir():
        raise IsADirectoryError(f"Expected a file, got a directory: {path}")

    if p.suffix.lower() not in {".pcap", ".pcapng"}:
        raise ValueError(f"Unsupported file extension: {p.suffix}")
    
    return rdpcap(p)


def import_pcap_mem(path: str):
    
    # validate pcap here?
    # validate_pcap_path()
    

    return rdpcap(path)
