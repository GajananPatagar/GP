import sys
from modules.brain_core import Brain

def main():
    print("=== GP AI SYSTEM START ===")

    brain = Brain()

    while True:
        query = input("\n>> ")

        if query.lower() in ["exit", "quit"]:
            break

        response = brain.process(query)
        print(f"\n[AI]: {response}")

if __name__ == "__main__":
    main()
