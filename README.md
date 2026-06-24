# EXPENSE TRACKER

## What is this project?
A simple command-line Expense Tracker application built with Python.
You can add expenses with an amount, description, category and date,
view all your expenses with the total, search expenses by category,
and delete expenses you no longer need. All data is saved in a JSON
file so your expenses are not lost when you close the program.

## Features
- Add new expenses with amount, description, category and date
- View all saved expenses with total amount
- View expenses sorted by category with category-wise total
- Search expenses by category
- Delete an expense by number
- Data is saved permanently using JSON file storage

## Preview
```
========================================
     WELCOME TO THE EXPENSE TRACKER
========================================
1. ADD EXPENSE
2. VIEW EXPENSES
3. VIEW ACCORDING TO THE CATEGORIES
4. DELETE EXPENSE
5. SEARCH EXPENSES
6. EXIT
________________________________________

| 1. Description: Buy Groceries
| Amount: 500.0 RS
| Categories: Food
| Date/Time: 2026-06-24 10:30

| 2. Description: Metro Card Recharge
| Amount: 200.0 RS
| Categories: Transport
| Date/Time: 2026-06-24 11:00

________________________________________
TOTAL AMOUNT = 700.0 RS
```

## How to run this project
1. Make sure Python is installed on your system
2. Open terminal or VS Code
3. Run the command: py Expensetracker.py

## Technologies used
- Python
- JSON (for saving and loading expense data)
- OS module (for file handling)
- datetime module (for recording date and time of expenses)

## What I learned from this project
While building this project I learned how to work with JSON files
in Python — saving, loading and updating data. I also learned how
to handle user input errors using try/except, how to categorize
and filter data using dictionaries, and how to structure a project
cleanly using multiple functions.

## Author
- Name: Yukti K
- LinkedIn: [Yukti Kshirsagar](https://www.linkedin.com/in/yukti-kshirsagar-59aa173a9/)
```