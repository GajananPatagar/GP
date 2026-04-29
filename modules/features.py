import datetime
import random

class FeatureEngine:

    def __init__(self):
        self.memory = []

    def store(self, text):
        self.memory.append(text)

    def handle(self, text):
        t = text.lower()

        if "time" in t:
            return str(datetime.datetime.now())

        if "date" in t:
            return str(datetime.date.today())

        if "random" in t:
            return str(random.randint(1,100))

        if "reverse" in t:
            return text[::-1]

        return None
