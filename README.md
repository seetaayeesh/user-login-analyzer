# User Login Analyzer

[راهنمای فارسی](README_FA.md)

A terminal exercise that groups manually entered login records by username, counts logins, and measures the time between consecutive entries.

## Quick install on Ubuntu

Run this command in a terminal with `curl` and Python 3.8 or newer.

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/seetaayeesh/user-login-analyzer/main/install.sh | bash'
```

Start the program with `~/.local/bin/user-login-analyzer`. Run the same install command to update. If needed, install the prerequisites with `sudo apt update && sudo apt install curl python3`.

To run from a local copy, use `python3 main.py` on Linux or macOS and `py main.py` on Windows. The program uses only the Python standard library.

## Enter records

Enter one record per line in the format `username, YYYY-MM-DD HH:MM:SS`. Use local timestamps from the same time zone. An empty line ends input and prints the report. Usernames are case-sensitive.

```text
ali, 2026-11-20 12:00:00
sara, 2026-11-20 09:00:00
ali, 2026-11-20 08:00:00
ali, 2026-11-21 08:00:00
ali, 2026-11-22 10:00:00
```

## Read the report

This example has 2 unique users and 5 login records. `sara` appears once, and `ali` appears 4 times. For users with more than 3 logins, the program sorts timestamps and subtracts consecutive times. The first interval for `ali` is 4 hours.

Records are entered by hand and kept for the current session. Invalid records produce an error message and input continues.

[MIT license](LICENSE)
