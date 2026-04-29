from modules.brain_core import Brain

def main():
    print("=== GP AI START ===")

    brain = Brain()

    while True:
        q = input("\n>> ")

        if q in ["exit", "quit"]:
            break

        print(brain.process(q))

if __name__ == "__main__":
    main()
