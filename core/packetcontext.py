from scapy.packet import Packet


class PacketContext:
    """Lightweight packet context object to hold original packet & basic metadata"""

    def __init__(self, packet: Packet, size: int, timestamp: float):
        self.packet = packet
        self.size = size
        self.timestamp = timestamp


# Reason for this is that metrics like packet length and timestamp are calculated once instead of
# during an ad-hoc basis within the analyzers
