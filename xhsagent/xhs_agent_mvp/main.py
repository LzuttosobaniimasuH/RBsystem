from core.orchestrator import Orchestrator

def load_novel():
    with open("data/novel.txt", "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    text = load_novel()

    system = Orchestrator()
    system.run(text)