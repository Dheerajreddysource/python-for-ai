#Expense Tracker
import json


expenses=[]     

category=input("Enter category:")

if category.isalpha():
    print(category)
else:
    print("Category should have only letter")

discription=input("Enter discription:") 

if discription.replace(" ","").isalpha():
    print(discription)
else:
    print("discription should have only letter")

try:
     amount=float(input("Enter the amount:"))
     amount_valid = True
except:
    amount_valid=False

category_valid= category.isalpha() 

discription_valid= discription.replace(" ","").isalpha()  

if not amount_valid or not category_valid or not discription_valid:
    print("Invalid Entry, please try again!")
else:
    expense={
    "amount":f"{amount:.2f}",
    "category":category,
    "discription":discription
    }
    expenses.append(expense) 
    print(expense)   


with open("expense.json","w") as file:
    json.dump(expenses,file)


    



   
