from scapy.all import rdpcap
from scapy.all import PacketList
from pathlib import Path

from core.reader import get_pcap_size, import_pcap_mem, stream_pcap
from core.constants import DEFAULT_MAX_MEM_SIZE
from datetime import datetime


class PacketEngine:
    def __init__(self, analyzers, mode):

        self.analyzers = analyzers  # a lst of analyzer instances
        self.mode = mode  # TODO: add mode type & string checking

        # internal fields
        self.start_time = datetime.now()  # datetime type
        self.end_time = 0
        self.pkt = None

    def read_packets(self, path: str):
        read_mode = self.mode

        if read_mode == "auto":
            if get_pcap_size(path) <= DEFAULT_MAX_MEM_SIZE:
                return import_pcap_mem(path)
            return stream_pcap(path)

        elif read_mode == "mem":
            return import_pcap_mem(path)

        elif read_mode == "stream":
            return stream_pcap(path)

        else:
            raise ValueError(f"Invalid packet read mode: {read_mode}")

    def analyze(self, path: str) -> None:

        self.pkt = self.read_packets(path) # incorporate self.pkt checking?
        # may need to remove this field and replace w a variable
        packets = self.read_packets(path)
        
        for packet in packets:
            print(packet.summary())
        
        
        print(f"ANALYZE TERMINATED, TYPE: {type(self.pkt)}")



def extract_fields(pkt: PacketList):
    # returns list?
    pass


def create_analyzers():
    pass


if __name__ == "__main__":
    pass
