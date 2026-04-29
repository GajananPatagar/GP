from modules.automation import AutomationBrain

class Brain:

    def __init__(self):
        self.auto = AutomationBrain()

    def process(self, text):
        return self.auto.act(text)
