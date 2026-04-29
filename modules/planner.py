class Planner:

    def detect(self, text: str) -> str:
        text = text.lower()

        if "motor" in text or "plc" in text:
            return "plc"

        return "general"
