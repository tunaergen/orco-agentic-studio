import sys
from orchestrator import Orchestrator


class DualOutput:
    def __init__(self, filepath):
        self.terminal = sys.stdout
        self.file = open(filepath, "w", encoding="utf-8")

    def write(self, msg):
        self.terminal.write(msg)
        self.file.write(msg)

    def flush(self):
        self.terminal.flush()
        self.file.flush()


if __name__ == "__main__":
    sys.stdout = DualOutput("log.txt")

    studio = Orchestrator()
    studio.run_scenario(
        "We are developing a 2D visual-novel detective game where every interrogation "
        "and observation decision the player makes is logged into a 'Decision Journal', "
        "and these logged choices ultimately determine the different endings of the game."
        "We need to design the core journal UI, create the new character sprites, "
        "and design a noir-style interrogation room background."
    )
