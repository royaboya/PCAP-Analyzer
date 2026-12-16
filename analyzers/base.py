from abc import ABC, abstractmethod
from scapy.packet import Packet
from typing import Any

from core.packetcontext import PacketContext


class BaseAnalyzer(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the unique name of the analyzer."""
        pass

    @abstractmethod
    def process(self, packet: PacketContext) -> None:
        """Process an individual packet and update internal metrics."""
        pass

    @abstractmethod
    def summarize(self) -> dict[str, Any]:
        """Return the aggregated analysis results."""
        pass

    @abstractmethod
    def reset(self) -> None:
        """Reset internal metrics for a new analysis."""
        pass

    def finalize(self) -> None:
        """Perform optional post-processing after all packets are processed."""
        pass