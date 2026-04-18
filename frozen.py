print("        FROZEN BUDGET CALCULATOR    ")

name = input("Enter your name: ")
age = float(input("Enter your age: "))

if age < 18:
     print("You are too young to use this calculator.")
     exit()
else:
     print(f"Hello {name}! Welcome to FROZEN BUDGET CALCULATOR.")

Num1 = float(input("\nEnter your starting number: "))

while True:
    print("\n             MENU           ")

    print(
          "1. Addition \n"
          "2. Subtraction \n"
          "3. Multiplication \n"
          "4. Division \n"
          "5. Reset (Start with a new number) \n"
          "6. Exit "
         )

    choice = input("Enter your choice (1-6): ")

    if choice in ["1", "2", "3", "4"]:
        Num2 = float(input(f"Enter the number to operate on (Current Total: {Num1}): "))

        if choice == "1":
            Num1 = Num1 + Num2
            print(f"--> The new total is: {Num1}")
        elif choice == "2":
            Num1 = Num1 - Num2
            print(f"--> The new total is: {Num1}")
        elif choice == "3":
            Num1 = Num1 * Num2
            print(f"--> The new total is: {Num1}")
        elif choice == "4":
            if Num2 == 0:
                print("--> Error: Cannot divide by zero. Try again.")
            else:
                Num1 = Num1 / Num2
                print(f"--> The new total is: {Num1}")

    elif choice == "5":
        print("\n--- Calculator Reset ---")
        Num1 = float(input("Enter a new starting number: "))

    elif choice == "6":
        print("Thank you for using the FROZEN BUDGET CALCULATOR. Stay frozen!")
        exit()

    else:
        print("Invalid choice. Please select a valid option from the menu.")