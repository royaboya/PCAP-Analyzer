# keep track of connections, byte counters, flow tables
from analyzers.base import BaseAnalyzer

class FlowAnalyzer(BaseAnalyzer):
    def __init__(self):
        self.flow = "" # idk yet
    
    @property
    def name(self) -> str:
        return "flow"
    
    def process(self, packet):
        pass
    
    def reset(self):
        pass
    
    def summarize(self):
        # probably would want dict for a standard format as opposed to other types & strings
        return {}