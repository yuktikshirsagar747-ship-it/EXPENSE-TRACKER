import json 
import os
from datetime import datetime
file='expenses.json'
expenses=[]
categories=['Food','Transport','Travel','Health','Bills','Education','Investment','Shopping','Others']
def save_file():
    with open (file,'w') as f:
        json.dump(expenses,f,indent=2)

def load_file():
    global expenses
    if os.path.exists(file):
        with open(file,'r') as f:
            expenses=json.load(f)
        
def add_expenses():
    print('=====Please enter your expenses=====')
    try:
        amount=float(input('Amount:-'))
    except ValueError:
        print("INVALID INPUT !;Enter the correct amount")
        return
    description=input('Description:- ').strip()
    if not description:
        print("Description can't be empty,Please enter the description ")
        return
    print('_'*30)
    print('---------CATEGORIES---------')
    for i, cat in enumerate(categories,1):
        print(f"{i}.{cat}")
    print('_'*30)
    try:
       choice=int(input("choose the categorie(ENTER NUMBER):-"))
       CATEGORIES=categories[choice-1]
    except ( ValueError,IndexError):
         print('Invalid Choice \nCategory is set as "Other" directly ')
         CATEGORIES="Others"
        
    expense={ 'Amount':amount ,
              "Description":description,
              'Categories':CATEGORIES,
              "Date":datetime.now().strftime("%Y-%m-%d %H:%M")
            }
    expenses.append(expense)
    save_file()
    print( "---------Expense Added successfully---------")

def view_expanse():
   if not expenses:
       print('----------NO EXPENSE IS ADDED YET----------')
       print('TOTAL=0')
       return

   TOTAL=0
   for i,exp in enumerate(expenses,1):
       print('_'*30)
       #print(file)
       print(f"|{i}.Description:{exp['Description']}\n|Amount:-{exp['Amount']}RS\n| Categories {exp['Categories']}\n|Date/Time:-{exp['Date']}")
       TOTAL+=exp['Amount']
   print('_'*30)
   print(f'TOTAL AMOUNT = {TOTAL} RS\n' )

def arrange_by_categories():
     if not expenses:
         print("NO EXPENSE IS AVAILABLE;HENCE NO CATEGORIES ARE AVAILABLE ")
         return
     total={}
     for exp in expenses:
         cat=exp['Categories']
         if cat not in total:
             total[cat]=0
         total[cat]=total[cat]+exp['Amount']
     print('-'*50)
     for cat ,amount in total.items():
         print(f'{cat}:{amount}RS')
     Total=sum(total.values())
     print("TOTAL:",Total )

def delete():
    if not expenses:
        print("---NO EXPENSE IS AVAILABLE YET---")
        return
    view_expanse()
    try:
        idx=int(input("---PLease Enter the number of expense you want to delete:-"))
        if idx<=0:
            print('----------INVALID INPUT----------')
            return
        removed=expenses.pop(idx-1)
        print(f'---------Deleted:-{removed["Description"]}---------')
        save_file()
    except(ValueError,IndexError):
        print('INVALID INPUT! ENTER THE CORRECT NUMBER')

def search_expense():
     if not expenses:
          print('----------NO EXPENSES AVAILABLE----------')
          return
     print("---------Categories---------")
     for i, cat in enumerate(categories,1): 
        print(f"{i}.{cat}")
     try:
         choice=int(input('Enter the index of the expense you want to search:-'))
         selected_CATEGORIES=categories[choice-1]
     except(ValueError,IndexError):
            print("---------INVALID INPUT--------- ")
            return
     filtered=[]
     for e in expenses:
        if e['Categories']==selected_CATEGORIES:
            filtered.append(e)
     if not filtered:
          print(f"----------NO EXPENSES AVAILABLE UNDER '{selected_CATEGORIES}'----------")
          return
     print(f"----------EXPENSES UNDER '{selected_CATEGORIES}'----------")
     for i,exp in enumerate(filtered,1):
        print(f"Description:-{exp['Description']}\n Amount:-{exp['Amount']}\n Date/Time:{exp['Date']}\n")

load_file()
while True:
    
    print('='*40)  
    print('WELCOME TO THE EXPENSES TRACKER')
    print('_'*40)
    print('1.ADD EXPENSE\n2.VIEW EXPENSES\n3.VIEW ACCORDING TO THE CATEGORIES\n4.DELETE EXPENSES\n5.SEARCH EXPENSES\n6.EXIT')
    print('_'*40)
    
    try:
        menu_choice=int(input('PLEASE ENTER THE INDEX OF YOUR CHOICE :-'))
    except ValueError:
         print('INVALID INPUT ! PLEASE ENTER A NUMBER BETWEEN 1-6.')
         continue
    if menu_choice==1:
         add_expenses()
    elif menu_choice==2:
         view_expanse()
    elif menu_choice==3:
         arrange_by_categories()
    elif menu_choice==4:
         delete()
    elif menu_choice==5:
         search_expense()
    elif menu_choice==6:
          print('THANKS FOR USING THE EXPENCE TRACKER!\n')
          break
    else:
         print('INVALID INPUT !ENTER BETWEEN (1-6)')