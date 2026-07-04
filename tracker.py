def expense_tracker():
    expense = {}

    while True:
        category = input("enter expense category(type'quit' to exit):").lower()
        if category == "quit":
            break
        amount = float(input("enter expense amount"))
        if category in expense:
            expense[category] += amount
        else:
            expense[category] = amount
            print("Expenses:")
            for category , amount in expense.items():
                print(f"{category.capitalize()}: ${amount:.2f}")
                
                expense_tracker

