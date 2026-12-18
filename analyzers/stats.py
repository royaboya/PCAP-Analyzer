from analyzers.base import BaseAnalyzer


class StatsAnalyzer(BaseAnalyzer):
    def __init__(self):
        pass

    def name(self) -> str:
        pass

    def process(self, packet) -> None:
        pass

    def reset(self) -> None:
        pass

    def summarize(self) -> dict:
        return "NONE"