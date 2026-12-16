from collections import Counter
from scapy.packet import Raw, Padding

from analyzers.base import BaseAnalyzer
from core.packetcontext import PacketContext


class ProtocolAnalyzer(BaseAnalyzer):
    def __init__(self):
        self.protocol_counts = Counter()
        self.protocol_bytes = Counter()

    @property
    def name(self) -> str:
        return "protocol"

    def process(self, context: PacketContext) -> None:
        protocols = {
            layer.__name__
            for layer in context.packet.layers()
            if layer not in (Raw, Padding)
        }

        for protocol in protocols:
            self.protocol_counts[protocol] += 1
            self.protocol_bytes[protocol] += context.size

    def reset(self) -> None:
        self.protocol_counts.clear()
        self.protocol_bytes.clear()

    def summarize(self) -> dict:
        return {
            "unique_protocols": len(self.protocol_counts),
            "protocols": {
                protocol: {
                    "packet_count": count,
                    "byte_count": self.protocol_bytes[protocol]
                }
                for protocol, count
                in self.protocol_counts.most_common()
            }
        }