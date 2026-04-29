from modules.vision import VisionSystem
from modules.control import ControlSystem
from modules.patterns import PatternRecognizer
from modules.reasoning import ReasoningEngine
from modules.project_clone import ProjectCloner
from modules.plc_workflow import PLCWorkflow

import time


class AutomationBrain:

    def __init__(self):
        self.vision = VisionSystem()
        self.control = ControlSystem()

        self.patterns = PatternRecognizer()
        self.reason = ReasoningEngine()
        self.cloner = ProjectCloner()
        self.workflow = PLCWorkflow()

    # -------------------------
    # Execute steps
    # -------------------------
    def run_steps(self, steps):
        results = []

        for step in steps:
            if "click" in step:
                target = step.replace("click", "").strip()

                pos = self.vision.find_text(target)

                if pos:
                    results.append(self.control.click(pos[0], pos[1]))
                else:
                    results.append(f"[NOT FOUND] {target}")

                time.sleep(1)

        return "\n".join(results)

    # -------------------------
    # MAIN LOGIC
    # -------------------------
    def act(self, cmd):

        cmd = cmd.lower()

        # 🔹 Learn pattern
        if cmd.startswith("learn pattern"):
            name = cmd.replace("learn pattern", "").strip()

            # For now: simple default steps
            steps = ["click file", "click new", "click robot"]

            return self.patterns.learn_pattern(name, steps)

        # 🔹 Use saved pattern
        pat = self.patterns.find_pattern(cmd)
        if pat:
            return self.run_steps(pat["steps"])

        # 🔹 Clone pattern
        if "clone" in cmd:
            pat = self.patterns.find_pattern(cmd)

            if pat:
                steps = self.cloner.clone(pat, 2)
                return self.run_steps(steps)

        # 🔹 Multi-step reasoning
        steps = self.reason.plan(cmd)
        if steps:
            return self.run_steps(steps)

        # 🔹 PLC generation
        if "plc" in cmd or "motor" in cmd:
            return self.workflow.build(cmd)

        return "[AUTO] No match"
