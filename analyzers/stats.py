from analyzers.base import BaseAnalyzer


class StatsAnalyzer(BaseAnalyzer):
    def __init__(self):
        pass

    @property
    def name(self) -> str:
        return "stats"

    def process(self, packet) -> None:
        pass

    def reset(self) -> None:
        pass

    def summarize(self) -> dict:
        return {}