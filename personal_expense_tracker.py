total = 0
average = 0
highest_expense = 0
min_expense = 0

expenses = [
    {"category": "Food", "amount": 25.50},
    {"category": "Transport", "amount": 10.00},
    {"category": "Shopping", "amount": 45.00},


]
expenses.append({
    "category": "Coffee",
    "amount": 8.50,
})
for expense in expenses:
    print(expense["category"], expense["amount"],"$")
    total += expense["amount"]

for expense in expenses:
    if expense["amount"] > 20:
        print(f"Expense: {expense['category']} - {expense['amount']}$")
average = total/len(expenses)
highest_expense = max(expenses, key=lambda x: x["amount"])
min_expense = min(expenses, key=lambda x: x["amount"])
print(f"Total: {total}$")
print(f"Average: {average:.2f}$")
print(f"Highest: {highest_expense['category']} - {highest_expense['amount']}$")
print(f"Minimum: {min_expense['category']} - {min_expense['amount']}$")