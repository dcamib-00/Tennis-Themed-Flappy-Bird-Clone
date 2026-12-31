import pandas as pd

_states = ["START_SCREEN", "PLAYING", "GAME_OVER"]


STATES = pd.DataFrame(_states, columns=["states"])
    
class state_machine():
    def __init__(self):
        self.current_state = "START_SCREEN"
        print("STATE_MACHINE: initialized")
    
    def check_state(self, state):
        if self.current_state == state:
            return True
        else:
            return False
    
    def change_state(self, state):
        if STATES["states"].str.contains(state).any():
            self.current_state = state
        else:
            print("STATE_MACHINE: state does not exist")

def clamp(n, minn, maxn):
    return max(minn, min(n, maxn))
    