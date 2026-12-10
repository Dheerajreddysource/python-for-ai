#Expense Tracker
import json
from datetime import datetime


expenses=[]     
def add_expense():
    category=input("Enter category:").strip()
    if not category:
       print("Category cannot be empty")
       return
    
    description=input("Enter description:").strip()
    if not description:
        print("description cannot be empty")
        return 

    try:
        amount=float(input("Enter the amount:"))
        if amount<=0:
            print("Amount must be positive")
            return
    except ValueError:
        print("Invalid amount")
        return
    
    else:
        expense={
        "amount":amount,
        "category":category,
        "description":description,
        "date":datetime.now().strftime("%d %b %Y,%I:%M %p")
        }
        expenses.append(expense) 
        print(expense) 
        save_expenses()

def save_expenses():
    
        with open("expense.json","w") as file:
            json.dump(expenses,file,indent=4)
        print("Expenses saved successfully")        

def show_expenses():
    if not expenses:
        print("No expenses")
        return
    print("----Transaction History----") 
    for ex in reversed(expenses):
        print(f"{ex.get('date','N/A')} | {ex['category']} | {ex['description']} | {ex['amount']:.2f}")
    total=sum(e["amount"]for e in expenses)
    print("-"*30)
    print(f"Total amount spent :{total:.2f}")

try: 
    with open("expense.json","r") as file:
        expenses=json.load(file)
    print(expenses)    
except FileNotFoundError:
    expenses=[] 
               
while True:
    print("\n1.Add expense\n2.List expenses\n3.Quit")
    choice=input("Choose: ")
    if choice == "1": 
        add_expense()
    elif choice == "2":
            show_expenses()
    elif  choice == "3":    
           break
    else:
        print("Invalid choice")
   

