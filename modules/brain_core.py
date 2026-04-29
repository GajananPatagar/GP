from modules.nl_plc import NLPLCCompiler
from modules.learning import LearningEngine
from modules.planner import Planner

class Brain:

    def __init__(self):
        self.compiler = NLPLCCompiler()
        self.learning = LearningEngine()
        self.planner  = Planner()

    def process(self, text: str):
        # Learn input
        self.learning.store(text)

        # Plan
        intent = self.planner.detect(text)

        # Execute
        if intent == "plc":
            program = self.compiler.compile(text)
            return program.to_structured_text()

        return "I am learning..."
