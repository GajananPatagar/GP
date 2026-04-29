class Planner:

    def detect(self, text):
        t = text.lower()

        if "motor" in t or "plc" in t:
            return "plc"

        return "general"
