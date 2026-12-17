from core.engine import PacketEngine
from pathlib import Path


def display_welcome_banner(mode, path) -> None:
    capture = Path(path).name if path else "None loaded"

    print("\nPacketScope v0.1.0")
    print("Interactive Packet Capture Analyzer")
    print("-" * 40)
    
    print(f"Capture:  {capture}")
    print(f"Mode:     {mode.capitalize()}")
    
    print("\nGetting started:")
    print("  load    Load a packet capture") # TODO POC
    print("  help    Display available commands")
    print("  exit    Exit PacketScope")
    print()
    
def display_help() -> None:
    print("\nHELP MENU\n")
    pass


def get_prompt(path: str | None = None) -> str:
    #Return the CLI prompt based on the active capture.
    if path is None:
        return "packetscope> "

    return f"packetscope({Path(path).name})> "


def prompt_command(path: str | None = None) -> str:
    #Prompt the user for a command.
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
        
def ensure_results(
    engine,
    path: str | None = None,
    active_path: str | None = None
):
    """Analyze a packet capture, prompting again on invalid paths."""
    while True:
        if path is None:
            path = prompt_file(active_path)

        try:
            return engine.analyze(path)

        except (FileNotFoundError, IsADirectoryError, ValueError) as e:
            print(f"[cli] Error: {e}")
            path = None

# Non-interactive CLI
def run_analyze(engine: PacketEngine) -> None:
    ensure_results(engine)

    print("[cli] non interactive")
    # Retrieve and display analysis results


# Interactive CLI
def run_cli_interactive(engine: PacketEngine) -> None:
    display_welcome_banner(engine.current_mode, engine.current_active_path)
    ensure_results(engine)

    while True:
        print("[cli] INTERACTIVE PROGRAM RUNNING")
        
        # SHOW ANALYZE RESULTS
        # PASSING IN PATH UPON EXECUTION SHOULD SHOW RESULTS
        break
    
    

    