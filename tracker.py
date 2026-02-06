class Watcher:
    def notice(self, msg):
        pass

class Screen(Watcher):
    def notice(self, msg):
        print(f"[Screen] {msg}")

class Record(Watcher):
    def notice(self, msg):
        print(f"[Record] {msg}")

""" 
    Advantages
    - Promotes loose coupling
    - Easier to add new observers
    - Supports event-driven architecture

    Dis-advantages
    - Hard to debug
    - Low performance when overhead observers
    - Not fully implemented
"""