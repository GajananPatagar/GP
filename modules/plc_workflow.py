from modules.nl_plc import NLPLCCompiler

class PLCWorkflow:

    def __init__(self):
        self.compiler = NLPLCCompiler()

    def build(self, text):
        program = self.compiler.compile(text)
        return program.to_structured_text()
