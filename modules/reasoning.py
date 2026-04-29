class ReasoningEngine:

    def plan(self, text):
        steps = []

        t = text.lower()

        if "open project" in t:
            steps += ["click file", "click open"]

        if "new project" in t:
            steps += ["click file", "click new"]

        if "add robot" in t:
            steps += ["click insert", "click robot"]

        if "save" in t:
            steps += ["click file", "click save"]

        return steps
