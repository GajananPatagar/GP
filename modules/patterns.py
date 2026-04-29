import json
import os

class PatternRecognizer:

    def __init__(self):
        self.path = "brain/patterns.json"
        os.makedirs("brain", exist_ok=True)

        if os.path.exists(self.path):
            with open(self.path) as f:
                self.patterns = json.load(f)
        else:
            self.patterns = []

    def learn_pattern(self, name, steps):
        pattern = {
            "name": name,
            "steps": steps
        }
        self.patterns.append(pattern)

        with open(self.path, "w") as f:
            json.dump(self.patterns, f, indent=2)

        return f"[PATTERN LEARNED] {name}"

    def find_pattern(self, text):
        for p in self.patterns:
            if p["name"] in text:
                return p
        return None
