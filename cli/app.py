from pathlib import Path

from core.engine import PacketEngine


# ---------------------------------------------------------------------------
# Display Functions
# ---------------------------------------------------------------------------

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


def display_help() -> None:
    """Display available CLI commands."""
    print("\nHELP MENU\n")


# ---------------------------------------------------------------------------
# Input and Prompt Functions
# ---------------------------------------------------------------------------

def get_prompt(path: str | None = None) -> str:
    """Return the CLI prompt based on the active capture."""
    if path is None:
        return "packetscope> "

    return f"packetscope({Path(path).name})> "


def prompt_command(path: str | None = None) -> str:
    """Prompt the user for a command."""
    return input(get_prompt(path)).strip()


def prompt_file(active_path: str | None = None) -> str:
    """Prompt the user for a non-empty packet capture path."""
    while True:
        path = input(
            f"{get_prompt(active_path)}Enter path to packet capture file: "
        ).strip()

        if path:
            return path

        print("[cli] Error: A file path is required.")


# ---------------------------------------------------------------------------
# Analysis Helpers
# ---------------------------------------------------------------------------

def ensure_results(engine: PacketEngine) -> None:
    """Analyze a packet capture, prompting again on invalid paths."""
    
    path = engine.current_active_path
    
    while True:
        if path is None:
            path = prompt_file(engine.current_active_path)

        try:
            engine.analyze(path)
            return

        except (FileNotFoundError, IsADirectoryError, ValueError) as e:
            print(f"[cli] Error: {e}")
            path = None


# ---------------------------------------------------------------------------
# CLI Entry Points
# ---------------------------------------------------------------------------

def run_analyze(engine: PacketEngine) -> None:
    """Run the non-interactive CLI."""
    ensure_results(engine)

    print("[cli] non interactive")
    # TODO: Retrieve and display analysis results.


def run_cli_interactive(engine: PacketEngine) -> None:
    """Run the interactive CLI."""
    display_welcome_banner(engine.current_mode, engine.current_active_path)
    ensure_results(engine)

    while True:
        print("[cli] INTERACTIVE PROGRAM RUNNING")
        # TODO: get engine summary, display
         
         
         
        # TODO: Handle interactive user commands.
        break