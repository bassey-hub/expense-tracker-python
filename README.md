# Expense Tracker CLI

A lightweight, terminal-based Python application designed to help users log and manage their daily expenses. The application persistently stores all expense data locally in a structured JSON format. 

---

## Features

* **Add Expenses:** Quickly log a new expense by providing a brief description and the amount spent.
* **View Expenses:** Display a formatted list of all recorded transactions.
* **Automatic Calculation:** Automatically calculates and displays the total amount spent across all entries.
* **Persistent Storage:** Data is automatically saved to and loaded from a local `expenses.json` file, ensuring no records are lost between sessions.
* **Currency Formatting:** Designed to handle and display monetary values in Naira (N) with standard two-decimal precision.

---

## Prerequisites

* **Python 3.x** installed on your local machine.
* Standard Python libraries only (`json`, `os`). No external dependencies required.

---

## Installation & Setup

**1. Clone the repository**
```bash
git clone [https://github.com/bassey-hub/expense-tracker-python.git](https://github.com/bassey-hub/expense-tracker-python.git)

```

**2. Navigate to the project directory**

```bash
cd "expense tracker"

```

**3. Run the application**
Execute the Python script in your terminal (assuming your file is named `main.py`):

```bash
python main.py

```

---

## Usage Guide

Upon running the script, you will be presented with an interactive menu. Enter the number corresponding to your desired action:

```text
> Expense Tracker CLI - What would you like to do?
1. Add Expense
2. View All Expenses
3. Exit

```

### Data Structure

The application automatically generates an `expenses.json` file in the root directory upon its first run. The data is structured as an array of objects:

```json
[
    {
        "item": "Coffee",
        "amount": 1500.00
    }
]

```

```

```
