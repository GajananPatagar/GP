from modules.automation import AutomationBrain

class Brain:

    def __init__(self):
        self.auto = AutomationBrain()

    def process(self, text):

        if any(k in text for k in ["click","learn","replay","read"]):
            return self.auto.act(text)

        return "AI ready"
