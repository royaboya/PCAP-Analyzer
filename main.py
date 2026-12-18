import argparse
import threading
from core.engine import PacketEngine

from analyzers.flows import FlowAnalyzer
from analyzers.protocol import ProtocolAnalyzer
from analyzers.stats import StatsAnalyzer


def start_web_background(file_path=None):
    """Runs the web summary server in a daemon thread so the main interface keeps control."""
    from web.app import run_server

    thread = threading.Thread(
        target=run_server, kwargs={"file": file_path}, daemon=True
    )
    thread.start()
    return thread


def build_parser():
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Packet analysis tool",
    )
    
    parser.add_argument(
    "--mode",
    choices=["auto", "mem", "stream"],
    default="auto",
    help="Packet reading mode (default: auto)",
    )
    
    
    subparsers = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    # python3 main.py interactive [file] [--web]
    p = subparsers.add_parser("interactive", help="interactive CLI view")
    p.add_argument(
        "file", nargs="?", help="capture file (optional, can also be given at runtime)"
    )
    p.add_argument(
        "--web", action="store_true", help="also run the web summary in the background"
    )


    # python3 main.py analyze/cli [file] [--web]
    p = subparsers.add_parser(
        "analyze", aliases=["cli"], help="non-interactive analysis printed to stdout"
    )
    p.add_argument("file", nargs="?", help="capture file to analyze")
    p.add_argument(
        "--web",
        action="store_true",
        help="after printing the output, keep the web summary running",
    )

    # python3 main.py gui [file] [--web]
    p = subparsers.add_parser("gui", help="interactive GUI")
    p.add_argument("file", nargs="?", help="capture file (optional)")
    p.add_argument(
        "--web", action="store_true", help="also run the web summary in the background"
    )

    # python3 main.py web [file]   (no --web option, so "web --web" is rejected by argparse)
    p = subparsers.add_parser("web", help="local web server for viewing the analysis")
    p.add_argument("file", nargs="?", help="capture file to serve")

    return parser


def main():
    args = build_parser().parse_args()

    print(f"mode: {args.mode}")
    packet_engine = PacketEngine(
        ([FlowAnalyzer(), ProtocolAnalyzer(), StatsAnalyzer()]), args.mode
    )
    
    # preanalyze if file is supplied upon program execution
    if args.file is not None:
        packet_engine.analyze(args.file)

    # normalize the alias (cli == analyze)
    if args.command == "cli":
        args.command = "analyze"

    if args.command == "web":
        from web.app import run_server

        run_server(engine=packet_engine)

    # cli/analyze
    elif args.command == "analyze":
        from cli.app import run_analyze

        run_analyze(engine=packet_engine)  # prints results to stdout
        if args.web:
            from web.app import run_server

            run_server(engine=packet_engine)  # blocks so the server stays up

    # cli interactive
    elif args.command == "interactive":
        if args.web:
            start_web_background(args.file)
        from cli.app import run_cli_interactive

        run_cli_interactive(engine=packet_engine)

    elif args.command == "gui":
        if args.web:
            start_web_background(args.file)
        from gui.app import run_gui

        run_gui(engine=packet_engine)


if __name__ == "__main__":
    main()
