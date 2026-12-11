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
               
   
def delete_expense():
    if len(expenses)==0:
        print("There are no Expenses")
        return
    print("---Select Expense to delete---")
    for index,ex in enumerate(reversed(expenses),start=1):
        print(f"{index} | {ex.get('date','N/A')} | {ex['category']} | {ex['description']} | {ex['amount']:.2f}")
    choice=input("Choose Transaction to delete:")
    try:
       choice=int(choice)
    except ValueError:
       print("Enter a valid number")
       return  
    if  choice<1 or choice>len(expenses):
        print("Invalid transaction number")
        return
    x=len(expenses)-choice
    print("For confirmation for deletion press yes")
    confirmation=input("Type yes for confim :").strip().lower()
    if confirmation=="yes":
            expenses.pop(x)
            save_expenses()
            print("Expense deleted successfully")
            return
    else:
        print("Deletion cancelled")
        return        
        
while True:
    print("\n1.Add expense\n2.List expenses\n3.Delete\n4.Quit")
    choice=input("Choose: ")
    if choice == "1": 
        add_expense()
    elif choice == "2":
            show_expenses()
    elif  choice == "3":       
           delete_expense()
    elif choice =="4":
        break       
    else:
        print("Invalid choice")
