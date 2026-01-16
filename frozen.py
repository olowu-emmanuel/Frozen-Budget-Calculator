print("         FROZEN BUDGET CALCULATOR        ")

name = input("Enter your name: ")

# --- AGE VERIFICATION ---
while True:
    try:
        age = float(input("Enter your age: "))
        if age < 18:
            print("You are too young to use this calculator")
            exit()
        else:
            print(f'Hello {name}! Welcome to Frozen budget calculator')
            break
    except ValueError:
        print("Invalid input!!!, Please enter a valid number.")

# --- INCOME ---
print("\n--- INCOME ---")
MonthlyIncome = float(input("Enter your Monthly Income: "))
OtherIncome = float(input("Enter your Other Income: "))
TotalIncome = MonthlyIncome + OtherIncome
print(f"Total Income: {TotalIncome}")

# --- EXPENSES (Dictionary Upgrade) ---
print("\n--- EXPENSES ---")
print("Enter your expenses. Type 'stop' when done.")

expense_list = []  # We will store dictionaries inside this list

while True:
    item_name = input("Enter expense name (e.g. Rice): ")

    if item_name.lower() == 'stop':
        break

    try:
        price = float(input(f"Enter cost for {item_name}: "))

        # --- THE BIG CHANGE IS HERE ---
        # We create a dictionary (a package) for this item
        item_data = {"name": item_name, "cost": price}

        # We append the whole dictionary to the list
        expense_list.append(item_data)
        print(f"Recorded: {item_name} -> {price}")

    except ValueError:
        print("Invalid amount! Please enter numbers only.")

# --- FINAL RECEIPT & CALCULATION ---
print("\n" + "=" * 30)
print(f"RECEIPT FOR {name.upper()}")
print("=" * 30)

TotalExpenses = 0  # Start at zero

# We loop through our list of dictionaries
for item in expense_list:
    # 1. Print the details (We access data using the keys "name" and "cost")
    print(f"{item['name']}:  {item['cost']}")

    # 2. Add the cost to our total
    TotalExpenses = TotalExpenses + item['cost']

Balance = TotalIncome - TotalExpenses

print("-" * 30)
print(f"Total Expenses:   {TotalExpenses}")
print(f"Remaining Balance: {Balance}")
print("=" * 30)

if Balance < 0:
    print("Warning: You are in debt!")
else:
    print("Great! You are within budget.")