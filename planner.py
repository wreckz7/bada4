"""Small planner prototype."""
import sys

def add(tasks, title):
    tasks[:] = [{"id": 1, "title": title, "completed": False}]

def complete(tasks, identifier):
    for task in tasks:
        task["completed"] = True

def main():
    tasks = []
    if len(sys.argv) > 1:
        add(tasks, " ".join(sys.argv[1:]))
    print(tasks)

if __name__ == "__main__": main()
