# TO DO LIST


#!/usr/bin/env python3
"""
todo.py  –  Minimal zero-dependency To-Do List CLI
Usage:
  python todo.py add "Buy milk"
  python todo.py list
  python todo.py update 2 "Buy oat milk"
  python todo.py done 2
  python todo.py delete 2
"""
import json, sys, os
from datetime import datetime

DB = "tasks.json"

def load_tasks():
    if not os.path.exists(DB):
        return []
    with open(DB) as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DB, "w") as f:
        json.dump(tasks, f, indent=2)

def add(desc):
    tasks = load_tasks()
    tasks.append({"id": len(tasks)+1,
                  "desc": desc,
                  "done": False,
                  "created": str(datetime.now())})
    save_tasks(tasks)
    print(f"Added task #{len(tasks)}: {desc}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for t in tasks:
        status = "✓" if t["done"] else " "
        print(f"{t['id']:>2} [{status}] {t['desc']}")

def update(tid, new_desc):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == tid:
            t["desc"] = new_desc
            save_tasks(tasks)
            print(f"Updated task #{tid}.")
            return
    print(f"Task #{tid} not found.")

def mark_done(tid):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == tid:
            t["done"] = True
            save_tasks(tasks)
            print(f"Marked task #{tid} done.")
            return
    print(f"Task #{tid} not found.")

def delete(tid):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != tid]
    save_tasks(tasks)
    print(f"Deleted task #{tid}.")

def usage():
    print("Commands: add | list | update | done | delete")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        usage(); sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "add" and len(sys.argv) >= 3:
        add(" ".join(sys.argv[2:]))
    elif cmd == "list":
        list_tasks()
    elif cmd == "update" and len(sys.argv) >= 4:
        update(int(sys.argv[2]), " ".join(sys.argv[3:]))
    elif cmd == "done" and len(sys.argv) >= 3:
        mark_done(int(sys.argv[2]))
    elif cmd == "delete" and len(sys.argv) >= 3:
        delete(int(sys.argv[2]))
    else:
        usage()