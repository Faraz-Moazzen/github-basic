import json
expenses = []
incomes = []
balance = 0
units = ["dollars","rials"]
unit = ""
third = False
#the third method
third_expense=0
third_save=0
third_invest=0
#;
def budgetbuddy():
    def add_income():
        try:
            if unit in units:
                global balance,third_expense,third_save,third_invest
                print("enter details about your income below")
                income_explanation = input("explain about your income : ")
                income_amount = float(input(f"how much is the income in {unit.title()}? "))
                if third:
                    one_third = income_amount/3
                    third_expense += one_third
                    third_save += one_third
                    third_invest += one_third
                income_date = input("when was the income ? ")
                income_data = {
                    "amount" : income_amount,
                    "date" : income_date,
                    "explanation" : income_explanation
                }
                incomes.append(income_data)  
                balance = balance + income_amount
                print("Income added successfully!")
                choose()
            else:
                print("You haven't choosed a financial unit yet.")
                print("choose a financial unit first.")
                financial_unit()
        except ValueError:
            print("Please enter a valid input.")
            choose()
    def view_incomes():
        if not incomes:
            print("No income recorded yet.")
            choose()
        else:
            print("Your incomes are:")
            print("")
            for index, income in enumerate(incomes, start=1):
                print(f"""{index}.\nexplanation : {income['explanation']}\nAmount : {income['amount']} {unit.title()}\ndate : {income['date']}""")
            print("")    
            return
    def financial_unit():
        global unit
        for u in units:
            print(u.title())
        person_unit = input("Which unit are you working with? choose form the list: ").lower()
        if person_unit in units:
            unit = person_unit
            print("financial unit set successfully!")
            choose()
        else:
            print("your input is not valid!")
            choose()
    def set_balance():
        global balance
        try :
            if unit in units:  
                income = float(input(f"Enter your account balance ({unit.title()}): "))
                balance += income
                print("Account balance set successfully!")
                print(f"your account balance is : {balance} {unit.title()}")
                choose()
            else:
                print("You haven't choosed a financial unit yet.")
                print("choose a financial unit first.")
                financial_unit()
        except ValueError:
            print("Please enter a valid number.")
            choose()
    def view_balance():
        global unit
        global balance
        print(f"Your account ballance is {balance} {unit.title()}")
        return
    def validation(choice):
        return 1 <= choice <=14
    def add_expense():
        try:
            if unit in units:
                global balance,third_expense
                print("enter details about your expense below")
                expense_explanation = input("explain about your expense : ")
                expense_amount = float(input(f"how much is the expense in {unit.title()}? "))
                if third:
                    third_expense -= expense_amount
                expense_date = input("when was the expense ? ")
                expense_data = {
                    "amount" : expense_amount,
                    "date" : expense_date,
                    "explanation" : expense_explanation
                }
                expenses.append(expense_data)  
                balance = balance - expense_amount
                print("Expense added successfully!")
                choose()
            else:
                print("You haven't choosed a financial unit yet.")
                print("choose a financial unit first.")
                financial_unit()
        except ValueError:
            print("Please enter a valid input.")
            choose()
    def edit_income():
        if not incomes:
            print("No incomes recorded yet.")
            choose()
        view_incomes()
        try:
            choice = int(input("Which income do you want to edit ? "))
            if 1 <= choice <= len(incomes):
                income_explanation = input("edit the explanation of income : ")
                income_amount = input(f"edit the amount of income in {unit} : ")
                income_date = input("edit the date of income : ")
                incomes[choice-1]["amount"] = income_amount
                incomes[choice-1]["date"] = income_date
                incomes[choice-1]["explanation"] = income_explanation
                print("income edited successfully!")
                choose()
            else:
                print("Please enter the exact number of the income.")
                choose()
        except ValueError:
            print("Please enter a valid number.")
            choose()
    def edit_expense():
        if not expenses:
            print("No expenses recorded yet.")
            choose()
        view_expenses()
        try:
            choice = int(input("Which expense do you want to edit ? "))
            if 1 <= choice <= len(expenses):
                expense_explanation = input("edit the explanation of expense : ")
                expense_amount = input("edit the amount of expense : ")
                expense_date = input("edit the date of expense : ")
                expenses[choice-1]["amount"] = expense_amount
                expenses[choice-1]["date"] = expense_date
                expenses[choice-1]["explanation"] = expense_explanation
                print("expense edited successfully!")
                choose()
            else:
                print("Please enter the exact number of the expense.")
                choose()
        except ValueError:
            print("Please enter a valid number.")
            edit_expense()
    def remove_income():
        if not incomes:
            print("No incomes recorded yet.")
            choose()
        view_incomes()
        try:
            choice = int(input("which income do you want to remove ? "))
            if 1 <= choice <= len(incomes):
                removed_income = incomes.pop(choice-1)
                print(f"income removed successfully! Removed : {removed_income}")   
                choose()
            else:
                print("Please enter the exact number of the income.")
                choose()
        except ValueError:
            print("Please enter a valid input.")
            choose()
    def remove_expense():
        if not expenses:
            print("No expenses recorded yet.")
            choose()
        view_expenses()
        try:
            choice = int(input("which expense do you want to remove ? "))
            if 1 <= choice <= len(expenses):
                removed_expense = expenses.pop(choice-1)
                print(f"expense removed successfully! Removed : {removed_expense}")   
                choose()
            else:
                print("Please enter the exact number of the expense.")
                remove_expense()
        except ValueError:
            print("Please enter a valid number.")
            choose()
    def view_expenses():
        if not expenses:
            print("No expenses recorded yet.")
            choose()
        else:
            print("Your expenses are:")
            print("")
            for index, expense in enumerate(expenses, start=1):
                print(f"""{index}.\nexplanation : {expense['explanation']}\nAmount : {expense['amount']} {unit.title()}\ndate : {expense['date']}""")
            print("")    
            return
    def save_data():
        if not expenses and not incomes and not balance and not unit:
            print("No data recorded yet.")
            choose()
        data = {
            "balance" : balance,
            "expenses" : expenses,
            "incomes" : incomes,
            "unit" : unit
        }
        with open("data.json","w") as file:
            json.dump(data,file,indent=4)
        print("Your data saved to 'data.json'!")
        choose()
    def load_data():
        global expenses,unit,balance,incomes  
        try:
            with open("data.json", "r") as file:
                loaded_data = json.load(file)  
                if isinstance(loaded_data, dict) and "expenses" in loaded_data and "incomes" in loaded_data and "balance" in loaded_data and "unit" in loaded_data:#if isinstance(loaded_data, list):
                    expenses = loaded_data["expenses"]
                    incomes = loaded_data["incomes"]
                    balance = loaded_data["balance"]
                    unit = loaded_data["unit"]
                    print("Data loaded successfully!")
                else:
                    print("Error: Loaded data is not in the correct format.")
        except FileNotFoundError:
            print("No saved data found.")
        except json.JSONDecodeError:
            print("Error: File contains invalid JSON.")
        choose()
    def greeting():
        print("\n")
        print("Hi!\nWelcome to BudgetBuddy!")
        print("This project is here to help you see your expenses, clarify them and as results help you to save.")
        print("BudgetBuddy is programmed by Faraz Moazzen.")
        print("Started on 1403/10/23")
        choose()
    def the_third_method():
        global third_expense,third_save,third_invest,balance
        third_expense == 0
        third_save == 0 
        third_invest == 0
        one_third = balance/3
        third_expense += one_third
        third_save += one_third
        third_invest += one_third
        return
    def choose():
        print("")
        print("1. Add income")
        print("2. Add expense")
        print("3. Set account balance")
        print("4. Set financial unit")
        print("5. View account balance")
        print("6. View incomes")
        print("7. View expenses")
        print("8. Remove income")
        print("9. Edit income")
        print("10. Edit expense")
        print("11. Remove expense")
        print("12. Save data")
        print("13. Load data")
        print("14. Methods")
        print("")
        try:
            choice = int(input("choose what to do by the number of the item-> "))
            if not validation(choice):
                print("Please select a number between 1 to 14")
                choose()
            if choice == 4:
                financial_unit()
            elif choice == 3:
                set_balance()
            elif choice == 5:
                view_balance()
                choose()
            elif choice == 2:
                add_expense()
            elif choice == 10:
                edit_expense()
            elif choice == 11:
                remove_expense()
            elif choice == 7:
                view_expenses()
                choose()
            elif choice == 12:
                save_data()
            elif choice == 13:
                load_data()
            elif choice == 1:
                add_income()
            elif choice == 6:
                view_incomes()
                choose()
            elif choice == 9:
                edit_income()
            elif choice == 8:
                remove_income()
            elif choice == 14:
                global third
                #third_expense,third_save,third_invest
                if third:
                    print("You're using the third method\nhere's the details of the third method:")
                    print(f"the amount of saving:{third_save}\nthe amount that you can spend:{third_expense}\nthe amount that you can invest:{third_invest}")
                print("Methods:\n1.third")
                m_ch = int(input("which method do you want to use or cancel using or type exit to -> "))
                if m_ch == 1:
                    if third:
                        third = False
                        print("Method canceled succesfully")
                        choose()
                    elif not third:
                        third = True
                        the_third_method()
                        print("Method applied succesfully")
                        choose()
        except ValueError:
            print('Please choose a valid number')
            choose()
    greeting()
budgetbuddy()