from scapy.all import rdpcap
from scapy.all import PacketList
from pathlib import Path

import core.reader
import datetime

class PacketEngine:
    def __init__(self, analyzers, mode):
        
        # need to define what kinds of fields to expect
        self.analyzers = analyzers # a lst of analyzer instances
        self.mode = mode
        
        # internal fields
        self.start_time = datetime.now() # datetime type
        self.end_time = 0
        
    def analyze(path:str):
        # calls reader which should automatically do type checking
        pass

def request_reader_mem(path):
    pass

def request_reader_stream():
    pass


def extract_fields(pkt: PacketList):
    # returns list?
    pass


def create_analyzers():
    pass



if __name__ == "__main__":
    pass
