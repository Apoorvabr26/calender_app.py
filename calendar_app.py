import os
import json
import calendar
import datetime as dt

DATA_FILE = "reminders.json"

# ---------- Storage helpers ----------
def _load():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def _save(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- Reminder operations ----------
def validate_date(date_str):
    try:
        dt.date.fromisoformat(date_str)
        return True
    except ValueError:
        return False


def add_reminder(date_str, text):
    data = _load()
    data.setdefault(date_str, []).append(text)
    _save(data)


def list_all_reminders():
    data = _load()
    if not data:
        print("No reminders yet.")
        return
    for d in sorted(data.keys()):
        print(f"\n{d}")
        for i, t in enumerate(data[d], 1):
            print(f"  {i}. {t}")


def list_by_date(date_str):
    data = _load()
    items = data.get(date_str, [])
    if not items:
        print("No reminders for this date.")
    else:
        for i, t in enumerate(items, 1):
            print(f"  {i}. {t}")


def delete_reminder(date_str, index_one_based):
    data = _load()
    items = data.get(date_str)
    if not items:
        print("No reminders for that date.")
        return
    idx = index_one_based - 1
    if idx < 0 or idx >= len(items):
        print("Invalid index.")
        return
    removed = items.pop(idx)
    if not items:
        data.pop(date_str, None)
    else:
        data[date_str] = items
    _save(data)
    print(f"Deleted: {removed}")


# ---------- Calendar helpers ----------
def show_month(year=None, month=None):
    today = dt.date.today()
    year = year or today.year
    month = month or today.month
    print("\n" + calendar.month(year, month))


# ---------- Menu UI ----------
def menu():
    while True:
        print("\n===== Calendar & Reminder =====")
        print("1) Show this month calendar")
        print("2) Show specific month calendar")
        print("3) Add reminder (YYYY-MM-DD)")
        print("4) List reminders for a date")
        print("5) List ALL reminders")
        print("6) Delete a reminder")
        print("0) Exit")
        choice = input("Select: ").strip()

        if choice == "1":
            show_month()
        elif choice == "2":
            y = int(input("Year (e.g., 2025): ").strip())
            m = int(input("Month (1-12): ").strip())
            show_month(y, m)
        elif choice == "3":
            d = input("Date (YYYY-MM-DD): ").strip()
            if not validate_date(d):
                print("Invalid date format.")
                continue
            text = input("Reminder text: ").strip()
            if not text:
                print("Empty reminder ignored.")
                continue
            add_reminder(d, text)
            print("Saved.")
        elif choice == "4":
            d = input("Date (YYYY-MM-DD): ").strip()
            if not validate_date(d):
                print("Invalid date format.")
                continue
            list_by_date(d)
        elif choice == "5":
            list_all_reminders()
        elif choice == "6":
            d = input("Date (YYYY-MM-DD): ").strip()
            if not validate_date(d):
                print("Invalid date format.")
                continue
            list_by_date(d)
            try:
                idx = int(input("Which number to delete? ").strip())
                delete_reminder(d, idx)
            except ValueError:
                print("Invalid number.")
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()