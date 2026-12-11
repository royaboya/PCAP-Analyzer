from typing import Final

SUPPORTED_PCAP_EXTENSIONS: Final[frozenset[str]] = frozenset({
    ".pcap",
    ".pcapng",
    ".cap"
})

DEFAULT_MAX_MEM_SIZE: int = 100 * 1024 * 1024
