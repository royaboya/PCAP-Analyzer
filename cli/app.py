# we need to pass in the engine so that downstream relies on it as a dependency


def display_menu():
    # interactive
    print("[cli] DISPLAY_MENU\n")


# stdoutput non-interactive
def run_analyze(file:str|None):
    
    if file is None:
        print ("NONE")
        
    
    print("[cli] non interactive")
    

# interactive cli
def run_cli(file:str | None):
    
    display_menu()
    
    if file is None:
        print("cli file is none")
        
    else:
        while True:
            print("[cli] INTERACTIVE PROGRAM RUNNING")
            
        
    




