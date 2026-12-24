
import json
import os
from datetime import datetime

FILE = "items.json"


def load_items():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved records.")
    return []


def save_items(items):
    with open(FILE, "w") as file:
        json.dump(items, file, indent=4)


def report_item(items):
    print("\n--- REPORT AN ITEM ---")

    name = input("Item name: ").strip()
    if not name:
        print("Item name cannot be empty.")
        return

    category = input("Category: ").strip()
    description = input("Description: ").strip()
    location = input("Campus location: ").strip()
    status = input("Enter lost or found: ").strip().lower()

    if status not in ["lost", "found"]:
        print("Invalid status.")
        return

    item = {
        "id": len(items) + 1,
        "name": name,
        "category": category,
        "description": description,
        "location": location,
        "status": status,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "recovered": False
    }

    items.append(item)
    save_items(items)

    print("Report submitted successfully!")


def view_items(items):
    print("\n--- ALL REPORTS ---")

    if not items:
        print("No reports available.")
        return

    for item in items:
        print("\n-------------------------")
        for key, value in item.items():
            print(key.capitalize(), ":", value)


def search_item(items):
    keyword = input("Enter item name, category or location: ").strip().lower()

    if not keyword:
        print("Search cannot be empty.")
        return

    matches = []

    for item in items:
        searchable = (
            item["name"] + " " +
            item["category"] + " " +
            item["location"]
        ).lower()

        if keyword in searchable:
            matches.append(item)

    if matches:
        for item in matches:
            print("\n", item)
    else:
        print("No matching reports found.")


def mark_recovered(items):
    try:
        item_id = int(input("Enter report ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for item in items:
        if item["id"] == item_id:
            item["recovered"] = True
            save_items(items)
            print("Item marked as recovered!")
            return

    print("Report ID not found.")


def main():
    items = load_items()

    while True:
        print("\n===== CAMPUS LOST & FOUND FINDER =====")
        print("1. Report an item")
        print("2. View all reports")
        print("3. Search an item")
        print("4. Mark item as recovered")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            report_item(items)
        elif choice == "2":
            view_items(items)
        elif choice == "3":
            search_item(items)
        elif choice == "4":
            mark_recovered(items)
        elif choice == "5":
            print("Thank you for using Campus Lost & Found Finder!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
