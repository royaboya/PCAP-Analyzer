
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path

from scapy.all import PacketList, rdpcap
from scapy.packet import Packet

from analyzers.base import BaseAnalyzer
from core.constants import DEFAULT_MAX_MEM_SIZE
from core.packetcontext import PacketContext
from core.reader import get_pcap_size, import_pcap_mem, stream_pcap

class PacketEngine:
    def __init__(self, analyzers, mode):

        self.analyzers : list[BaseAnalyzer] = analyzers  
        self.mode : str = mode  # TODO: add mode type & string checking

        # internal fields, TODO: add _ annotation
        self.start_time = datetime.now()
        self.end_time = 0
        self.pkt = None
        self._has_results : bool = False

        # todo: determine if default should be None
        self._curr_active_path = ""
        
        self.total_pkt_count : int = 0
        self.total_bytes = 0
        
        self.summaries = []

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
        self._reset_state()

        # read packets throws exception if invalid path
        packets: PacketList | Iterator[Packet] = self.read_packets(path)
                
        for packet in packets:
            ctx = PacketContext(packet, len(packet), float(packet.time))
            
            self.total_pkt_count += 1
            self.total_bytes += ctx.size
            
            for analyzer in self.analyzers:
                analyzer.process(ctx)

        # set fields once we have confirmed that we have analyzed the path
        self._curr_active_path = path
        self._has_results = True
       
    def _reset_state(self):
        self.total_pkt_count = 0
        self.total_bytes = 0
        
        for analyzer in self.analyzers:
            analyzer.reset()
        
    
    def retrieve_summary(self) -> dict:
        """Collect and return summaries from all analyzers."""
        return {
            analyzer.name: analyzer.summarize()
            for analyzer in self.analyzers
        }
        
    
    def has_results(self) -> bool:
        return self._has_results

    @property
    def current_mode(self) -> str:
        return self.mode
    
    @property
    def current_active_path(self) -> str:
        return self._curr_active_path

if __name__ == "__main__":
    pass
