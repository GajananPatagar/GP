from typing import Dict
from datetime import datetime

class PLCProgram:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.variables = []
        self.st_code = ""
        self.created = datetime.now().isoformat()

    def to_structured_text(self):
        lines = [
            f"PROGRAM {self.name}",
            "VAR"
        ]

        for v in self.variables:
            lines.append(f"{v['name']} : BOOL;")

        lines += [
            "END_VAR",
            self.st_code,
            "END_PROGRAM"
        ]

        return "\n".join(lines)


class NLPLCCompiler:

    def __init__(self):
        self.handlers = {
            "on": self._turn_on,
            "off": self._turn_off
        }

    def compile(self, text: str) -> PLCProgram:
        prog = PLCProgram("AutoProg", text)

        if "on" in text:
            self._turn_on(prog, text)
        elif "off" in text:
            self._turn_off(prog, text)

        return prog

    def _turn_on(self, prog, text):
        device = self._get_device(text)

        prog.variables.append({"name": device})
        prog.st_code += f"{device} := TRUE;\n"

    def _turn_off(self, prog, text):
        device = self._get_device(text)

        prog.variables.append({"name": device})
        prog.st_code += f"{device} := FALSE;\n"

    def _get_device(self, text):
        words = text.split()
        return words[-1].upper()
