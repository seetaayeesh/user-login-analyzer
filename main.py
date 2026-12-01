"""Summarize login records entered in the terminal."""

import sys
from datetime import datetime


TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def read_line(prompt):
    while True:
        print(prompt, end="", flush=True)
        line = sys.stdin.buffer.readline()
        if not line:
            raise EOFError
        try:
            return line.decode(sys.stdin.encoding or "utf-8").strip()
        except UnicodeDecodeError:
            print("Invalid text encoding. Please enter the line again.")


def collect_logins():
    users = {}
    print("Enter one login per line as username, YYYY-MM-DD HH:MM:SS.")
    print("Press Enter on an empty line to show the report.")

    while True:
        try:
            record = read_line("Login: ")
        except EOFError:
            return users
        if not record:
            return users

        try:
            username, timestamp = record.split(",", 1)
            username = username.strip()
            if not username:
                raise ValueError
            login_time = datetime.strptime(timestamp.strip(), TIME_FORMAT)
        except ValueError:
            print("Invalid record. Use a username and YYYY-MM-DD HH:MM:SS.")
            continue

        users.setdefault(username, []).append(login_time)


def show_report(users):
    total = sum(len(logins) for logins in users.values())
    print(f"\nTotal unique users: {len(users)}")
    print(f"Total login records: {total}")
    print("\nLogin count per user")
    for username, logins in users.items():
        print(f"{username}: {len(logins)} login(s)")

    single = [name for name, logins in users.items() if len(logins) == 1]
    print("\nUsers with one login")
    print("\n".join(single) or "None.")

    frequent = {name: logins for name, logins in users.items() if len(logins) > 3}
    print("\nUsers with more than 3 logins")
    if not frequent:
        print("None.")

    for name, logins in frequent.items():
        print(f"{name}: {len(logins)} login(s)")
        # Sort first, then compare each timestamp with its next neighbor.
        ordered = sorted(logins)
        for earlier, later in zip(ordered, ordered[1:]):
            print(f"  {earlier} -> {later} | Interval: {later - earlier}")


def main():
    users = collect_logins()
    if users:
        show_report(users)
    else:
        print("\nNo login records were entered.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
