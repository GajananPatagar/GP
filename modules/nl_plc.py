class PLCProgram:

    def __init__(self,name):
        self.name = name
        self.vars = []
        self.code = ""

    def to_structured_text(self):
        lines = ["PROGRAM Auto","VAR"]

        for v in self.vars:
            lines.append(f"{v}: BOOL;")

        lines += ["END_VAR",self.code,"END_PROGRAM"]
        return "\n".join(lines)


class NLPLCCompiler:

    def compile(self,text):
        p = PLCProgram("Auto")

        if "on" in text:
            p.vars.append("MOTOR")
            p.code += "MOTOR := TRUE;"

        if "off" in text:
            p.vars.append("MOTOR")
            p.code += "MOTOR := FALSE;"

        return p
