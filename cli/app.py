from pathlib import Path

from core.engine import PacketEngine
from cli.display import display_results, display_help, display_welcome_banner

# /cli/app.py 
# Acts as a controller for the interactive/non-interactive CLI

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
    display_results(engine.retrieve_summary())

    print("[cli] non interactive")
    # TODO: Retrieve and display analysis results.


def run_cli_interactive(engine: PacketEngine) -> None:
    """Run the interactive CLI."""
    display_welcome_banner(engine.current_mode, engine.current_active_path)
    
    if not engine.has_results():
        ensure_results(engine)

    display_results(engine.retrieve_summary())
     
    while True:
        
        cmd = prompt_command(engine.current_active_path).lower()
        
        match cmd:
            case "help":
                display_help()

            case "load":
                path = prompt_file(engine.current_active_path)
                ensure_results(engine, path)
                display_results(engine.retrieve_summary())
                
                # test simplified ver
                #ensure_results(engine)
                #display_results(engine.retrieve_summary())

            case "summary":
                if engine.has_results:
                    display_results(engine.retrieve_summary())
                else:
                    print("[cli] No capture loaded.")

            case "reset":
                engine.reset()
                print("[cli] Analysis results cleared.")

            case "exit" | "quit":
                print("[cli] Exiting PacketScope.")
                break

            case "":
                continue

            case _:
                print(f"[cli] Unknown command: {cmd}")
                print("Type 'help' for available commands.")
        