# JSON display formatting
from json import dumps
from pathlib import Path


def display_results(json_summary:dict):
    """Display the packet analysis summary as formatted JSON."""
    print(dumps(json_summary, indent=4))
    
    
def display_help() -> None:
    """Display available interactive commands."""
    print("\nAvailable Commands")
    print("-" * 45)
    print("  help       Display available commands")
    print("  load       Load and analyze a new capture")
    print("  summary    Display current analysis results")
    print("  reset      Clear current analysis results")
    print("  exit       Exit PacketScope")
    print("  quit       Exit PacketScope")
    print()
    
    
    
def display_welcome_banner(mode: str, path: str | None) -> None:
    """Display the welcome banner and initial capture information."""
    capture = Path(path).name if path else "None loaded"

    print("\nPacketScope v0.1.0")
    print("Interactive Packet Capture Analyzer")
    print("-" * 40)

    print(f"Capture:  {capture}")
    print(f"Mode:     {mode.capitalize()}")

    print("\nGetting started:")
    print("  load    Load a packet capture")
    print("  help    Display available commands")
    print("  exit    Exit PacketScope")
    print()