from agents.game_designer import GameDesignerAgent
from agents.programmer import ProgrammerAgent
from agents.artist import ArtistAgent
from agents.marketing import MarketingAgent
from agents.ceo import CEOAgent
from agents.qa import QAAgent


class Orchestrator:
    def __init__(self):
        self.designer = GameDesignerAgent()
        self.programmer = ProgrammerAgent()
        self.artist = ArtistAgent()
        self.marketing = MarketingAgent()
        self.ceo = CEOAgent()
        self.qa = QAAgent()

    def run_scenario(self, request: str) -> dict:
        results = {}
        print(f"\n{'='*60}")
        print(f"INCOMING REQUEST: {request}")
        print(f"{'='*60}\n")

        output = self.designer.respond(request)
        results["designer"] = output
        print(f"[Game Designer]\n{output}\n")

        output = self.programmer.respond(output)
        results["programmer"] = output
        print(f"[Programmer]\n{output}\n")

        output = self.artist.respond(output)
        results["artist"] = output
        print(f"[Art & UI]\n{output}\n")

        output = self.marketing.respond(output)
        results["marketing"] = output
        print(f"[Marketing]\n{output}\n")

        output = self.ceo.respond(output)
        results["ceo"] = output
        print(f"[CEO]\n{output}\n")

        output = self.qa.respond(output)
        results["qa"] = output
        print(f"[QA]\n{output}\n")

        return results