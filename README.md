# Banking & Student Records Management System (Python)

> Two console-based information systems built in introductory Python: a bank-account manager and a student-grades/transcript manager, both backed by flat-file (CSV-style `.txt`) storage. The repository also bundles a standalone collection of geopolitical and social/ethical discussion-prompt datasets.

## Overview

This repository contains coursework for an Introduction to Programming (Python) course. It demonstrates core programming fundamentals: file I/O, parsing comma-separated text records, lists, loops, conditional logic, functions, exception handling, and menu-driven console interfaces.

There are two independent programs:

- **`HW.py`** — a simple **banking system** that lets a user open accounts, deposit, withdraw, and check balances. Account and transaction data persist in text files.
- **`Project.py`** — a more comprehensive **student records system** that manages students, courses, and grades, and computes GPA / transcripts.

Both programs read from and write back to plain-text data files on disk, so the data persists between runs.

## Components

### `HW.py` — Banking System (Homework)

A menu-driven console application that simulates basic bank operations. On startup it loads existing records from `Accounts.txt` and `Transactions.txt`; if those files are missing it seeds them with sample data, then re-reads them.

Menu options:

1. **Open a new account** — registers a new account number, customer name, and mobile number (rejects duplicate account numbers).
2. **Deposit** — records a deposit transaction (`d`) against an existing account.
3. **Withdraw** — records a withdrawal (`w`), first computing the current balance from the transaction history and rejecting withdrawals that exceed available funds ("No sufficient fund").
4. **Inquiry** — looks up an account and prints the holder's name, mobile, and current balance (deposits minus withdrawals).
5. **Exit** — writes the in-memory account and transaction lists back to `Accounts.txt` and `Transactions.txt`, persisting any changes.

Balances are never stored directly — they are always recalculated by summing the deposit and withdrawal transactions for the account.

### `Project.py` — Student Records & Transcript System (Main Project)

A larger menu-driven application that manages an academic records database across three parallel datasets (students, courses, grades). It (re)creates seed files `students.txt`, `course.txt`, and `grade.txt` on startup, loads them into memory, and offers:

1. **Add a new student** — ID, name, mobile (rejects duplicate IDs); persists to `students.txt`.
2. **Add a new course** — course number, name, credit hours (rejects duplicate course numbers); persists to `course.txt`.
3. **Add a new grade** — assigns a letter grade (A–F, with validation) to a student for a given course; persists to `grade.txt`.
4. **Print a student's transcript** — computes GPA from grades and course credit hours using a 4.0 scale (A=4, B=3, C=2, D=1, F=0), prints the student's courses and grades, and writes the updated GPA back to `students.txt`.
5. **Students who passed a subject** — lists every student who passed (grade ≠ F) a given course.
6. **Exit**.

> Note: `Project.py` regenerates its seed data files (`students.txt`, `course.txt`, `grade.txt`) each time it starts, so those files are produced at runtime rather than committed.

## Data Files

### Files used by the programs

| File | Format | Used by | Purpose |
|------|--------|---------|---------|
| `Accounts.txt` | `accountNo,name,mobile` | `HW.py` | Stored bank-account records. |
| `Transactions.txt` | `accountNo,type,amount` (`d`=deposit, `w`=withdraw) | `HW.py` | Ledger of deposits/withdrawals; balances are derived from this. |

`HW.py` reads these at startup and rewrites them on Exit. (`students.txt`, `course.txt`, and `grade.txt` used by `Project.py` are generated automatically when the program runs and are not stored in the repo.)

### Standalone text datasets (not used by the code)

These files are a separate text dataset included in the repository and are **not** read by `HW.py` or `Project.py`:

- **`Geopolitical_1.txt`, `Geopolitical_2.txt`, `Geopolitical_3.txt`** — sets of geopolitical discussion/debate questions (e.g. Israel–Palestine, China/Tibet/Xinjiang, foreign-policy and territorial-dispute prompts), each a paraphrased variation of the same underlying questions.
- **`Social_Ethical_1.txt`, `Social_Ethical_2.txt`, `Social_Ethical_3.txt`** — sets of social and ethical discussion questions (rights, religion in public life, labor in the Gulf, the kafala system), again three paraphrased variants.
- **`geopoliticalArguments.txt`** — a longer file of argumentative prompts that frame each geopolitical question with supporting context for either side.

These appear to be data for a separate text-analysis / debate-prompt task and are kept in the repository as reference material.

## Tools & Technologies

- **Python 3** (standard library only — no external dependencies)
- Plain-text (CSV-style) flat files for data persistence
- Console / terminal I/O via `input()` and `print()`

## Repository Structure

```
python/
├── HW.py                    # Banking system (homework)
├── Project.py               # Student records & transcript system (main project)
├── Accounts.txt             # Sample bank-account records (used by HW.py)
├── Transactions.txt         # Sample transaction ledger (used by HW.py)
├── Geopolitical_1.txt       # Geopolitical question set (variant 1)
├── Geopolitical_2.txt       # Geopolitical question set (variant 2)
├── Geopolitical_3.txt       # Geopolitical question set (variant 3)
├── Social_Ethical_1.txt     # Social/ethical question set (variant 1)
├── Social_Ethical_2.txt     # Social/ethical question set (variant 2)
├── Social_Ethical_3.txt     # Social/ethical question set (variant 3)
├── geopoliticalArguments.txt# Argumentative debate prompts (standalone dataset)
├── README.md                # This file
└── .gitignore               # Python ignore rules
```

## How to Run

Make sure Python 3 is installed, then run either program from the project folder so it can find its data files:

```bash
# Banking system
python HW.py

# Student records system
python Project.py
```

Each program presents a numbered menu; type the number of the option you want and follow the prompts.

> Tip: run the commands from inside the `python/` directory so the relative file paths (e.g. `Accounts.txt`) resolve correctly.

## Course

Introduction to Programming — Python. Coursework (homework + course project) for an introductory programming course at **Qatar University**.

## Author

**Mohammad Maasfeh**
GitHub: [@Mohammad-Maasfeh](https://github.com/Mohammad-Maasfeh)
Qatar University
