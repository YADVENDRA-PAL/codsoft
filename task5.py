# Contact Book

#!/usr/bin/env python3
"""
contacts.py – a tiny address-book CLI
-------------------------------------
Commands
  add               interactive add
  list              show all
  search <query>    search by name OR phone
  update <id>       interactive update
  delete <id>
"""

import json, os, sys, re
DB = "contacts.json"
FIELDS = ("name", "phone", "email", "address")

# -------------------------------------------------
# helpers
# -------------------------------------------------
def load():
    if not os.path.exists(DB):
        return []
    with open(DB) as f:
        return json.load(f)

def save(contacts):
    with open(DB, "w") as f:
        json.dump(contacts, f, indent=2)

def next_id(contacts):
    return max([c["id"] for c in contacts], default=0) + 1

def pretty(c):
    return f"{c['id']:>2} | {c['name']:<15} | {c['phone']:<12} | {c['email']:<20} | {c['address']}"

# -------------------------------------------------
# core actions
# -------------------------------------------------
def add_contact():
    data = {f: input(f"{f.title()}: ").strip() for f in FIELDS}
    contacts = load()
    data["id"] = next_id(contacts)
    contacts.append(data)
    save(contacts)
    print("✅ Contact added.")

def list_contacts():
    contacts = load()
    if not contacts:
        print("No contacts."); return
    print("ID | Name            | Phone        | Email                | Address")
    for c in contacts:
        print(pretty(c))

def search_contacts(query):
    contacts = load()
    query = query.lower()
    results = [c for c in contacts
               if query in c["name"].lower() or query in c["phone"]]
    if not results:
        print("No matches.")
    else:
        for c in results:
            print(pretty(c))

def update_contact(cid):
    contacts = load()
    c = next((c for c in contacts if c["id"] == cid), None)
    if not c:
        print("❌ ID not found"); return
    print("Leave blank to keep current value.")
    for f in FIELDS:
        val = input(f"{f.title()} [{c[f]}]: ").strip()
        if val:
            c[f] = val
    save(contacts)
    print("✅ Updated.")

def delete_contact(cid):
    contacts = load()
    contacts = [c for c in contacts if c["id"] != cid]
    save(contacts)
    print("✅ Deleted.")

# -------------------------------------------------
# CLI dispatcher
# -------------------------------------------------
def usage():
    print("Usage: python contacts.py add|list|search <q>|update <id>|delete <id>")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        usage(); sys.exit(1)
    cmd = sys.argv[1].lower()
    try:
        if cmd == "add":
            add_contact()
        elif cmd == "list":
            list_contacts()
        elif cmd == "search" and len(sys.argv) >= 3:
            search_contacts(sys.argv[2])
        elif cmd == "update" and len(sys.argv) >= 3:
            update_contact(int(sys.argv[2]))
        elif cmd == "delete" and len(sys.argv) >= 3:
            delete_contact(int(sys.argv[2]))
        else:
            usage()
    except ValueError:
        print("ID must be an integer.")