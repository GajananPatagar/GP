import os

class LearningEngine:

    def __init__(self):
        os.makedirs("brain", exist_ok=True)

    def store(self, text):
        with open("brain/memory.txt","a") as f:
            f.write(text+"\n")
