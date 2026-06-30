# Frozen Budget Calculator 💰

This is a Python command-line utility I built to help track income and daily expenses. 

It is designed to be completely dynamic. Instead of asking for a set number of expenses, it lets you keep typing in items until you specifically type "stop". Behind the scenes, it packages each expense into a dictionary and stores them in a list, which makes generating the final receipt super clean and organized.

# What it does
* Bulletproof Inputs: Uses `try/except` blocks during the age verification and expense entry. If a user accidentally types a word instead of a number, the program catches the error and asks them to try again instead of crashing.
* Age Gate: A quick check to ensure the user is 18 or older.
* Dynamic Expense Tracking: You can enter as many expenses as you want. The program bundles the name and cost of each item into a dictionary for easy tracking.
* Automated Receipt: Once you are done entering items, it prints a clean, formatted receipt showing every item you bought, your total expenses, and your remaining balance.
* Debt Warning: Evaluates your final balance and warns you if your expenses exceeded your income!

# How to run it locally
If you want to track your budget on your own machine, clone the repository and run the Python file.

Using your terminal (assuming you save the file as `budget.py`):
```bash
python budget.py
