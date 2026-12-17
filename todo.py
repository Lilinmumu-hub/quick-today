#!/usr/bin/env python3
"""A tiny local command-line todo list."""
import argparse
import json
from pathlib import Path

DB = Path.home() / ".quick-todo.json"

def load():
    try:
        return json.loads(DB.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []

def save(items):
    DB.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description="A tiny local todo list")
    commands = parser.add_subparsers(dest="action", required=True)
    add = commands.add_parser("add", help="add a task")
    add.add_argument("task")
    commands.add_parser("list", help="show tasks")
    done = commands.add_parser("done", help="mark a task complete")
    done.add_argument("id", type=int)
    args = parser.parse_args()
    items = load()
    if args.action == "add":
        items.append({"task": args.task, "done": False})
        save(items)
        print(f"Added: {args.task}")
    elif args.action == "list":
        if not items:
            print("No tasks yet.")
        for i, item in enumerate(items, 1):
            print(f"{i}. [{'x' if item['done'] else ' '}] {item['task']}")
    elif args.action == "done":
        if not 1 <= args.id <= len(items):
            parser.error(f"task id must be between 1 and {len(items)}")
        items[args.id - 1]["done"] = True
        save(items)
        print(f"Completed task {args.id}.")

if __name__ == "__main__":
    main()
