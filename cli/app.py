# we need to pass in the engine so that downstream relies on it as a dependency
from core.engine import PacketEngine

def display_menu():
    # interactive
    print("[cli] DISPLAY_MENU\n")


# stdoutput non-interactive
def run_analyze(file:str|None, engine:PacketEngine):
    if file is None:
        print("Enter Path to packet capture file:")

    engine.analyze(file) # this should store the result within the engine
    print("[cli] non interactive")
    

# interactive cli
def run_cli(file:str | None, engine:PacketEngine):
    
    display_menu()
    
    if file is None:
        print("[cli] file is none, 1 path required")
        
    else:
        engine.analyze(file)
        while True:
            print("[cli] INTERACTIVE PROGRAM RUNNING")
            break
            
            
            
            
        
    




