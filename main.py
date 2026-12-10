#Expense Tracker
import json


expenses=[]     
def add_expense():
    category=input("Enter category:")

    if category.isalpha():
        print(category)
    else:
        print("Category should have only letter")

    description=input("Enter description:") 

    if description.replace(" ","").isalpha():
        print(description)
    else:
        print("description should have only letter")

    try:
        amount=float(input("Enter the amount:"))
        amount_valid = True
    except ValueError:
        amount_valid=False

    category_valid= category.isalpha() 

    description_valid= description.replace(" ","").isalpha()  

    if not amount_valid or not category_valid or not description_valid:
        print("Invalid Entry, please try again!")
    else:
        expense={
        "amount":amount,
        "category":category,
        "description":description
        }
    expenses.append(expense) 
    print(expense)   
add_expense()

with open("expense.json","w") as file:
    json.dump(expenses,file)


    



   

