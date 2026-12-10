from typing import Final

SUPPORTED_PCAP_EXTENSIONS: Final[frozenset[str]] = frozenset({
    ".pcap",
    ".pcapng"
})

DEFEAULT_MAX_MEM_SIZE: int = 100 # assume MiB

