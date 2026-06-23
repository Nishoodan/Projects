from expense import Expense
import calendar 
import datetime


def main():
    print("Running expense tracker")
    expense_file_path = "expense.csv"
    budget = 2000
    #Expense input

    expense = get_user_expense()


    #write file

    save_expense_to_file(expense, expense_file_path)


     #Read file and summarize it

    summarize_expenses(expense_file_path,budget)



def get_user_expense():
    print("Getting User Expense")
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amount: "))
    print(f"You've entered {expense_name}, {expense_amount}")


    expense_categories = [
        "🍜 Food",
        "🏚️ Home",
        "🏢 Work",
        "🎉 Fun",
        "🎵 Misc"
    ]

    while True:
        print("Select Catogries")
        for i, categories_name in enumerate(expense_categories):
            print(f"{i+1}. {categories_name}")

        value_range = f"1-{len(expense_categories)}"


        selected_index = int(input(f"Enter a category number in range {value_range}: "))-1
        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(name = expense_name, category = selected_category, amount = float(expense_amount)) 
            return new_expense
        else:
            print("Invalid option try again")


def save_expense_to_file(expense: Expense,expense_file_path):
    print(f"Saving User Expenses {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")

def summarize_expenses(expense_file_path, budget):
    print("Summarizing User Expensing")
    expenses = []
    with open(expense_file_path,"r", encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_category, expense_amount = line.strip().split(",")
            line_expense = Expense(name = expense_name, amount= float(expense_amount), category = expense_category)
            expenses.append(line_expense)

    amount_by_category = {}

    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount

        else:
            amount_by_category[key] = expense.amount 
    print("expenses by category")
    for key, amount in amount_by_category.items():
        print(f"  {key}   ${amount:.2f}")


    total_spent = sum([x.amount for x in expenses])
    print(f"you have spent $ {total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"Budget Remaining: $ {remaining_budget:.2f}")


    # Get the current date
    now = datetime.datetime.now()
    
    # Get the number of days in the current month
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    
    # Calculate the remaining number of days in the current month
    remaining_days = days_in_month - now.day
    
    print("Remaining days in the current month:", remaining_days)

    daily_budget = remaining_budget / remaining_days

    print(f"Budget per day: ${daily_budget:.2f}")
if __name__ == "__main__":
    main()