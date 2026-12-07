#Michael Kodel
#12/6/2026
#P5LAB
#This program will calculate the change owed to a customer


import random

def disperse_change(change):

    #Converting the value to an integer
    change = round(change * 100)
    print(f"Change owed as integer: {change}")

    #Determine how many dollars are needed
    dollars = change // 100
    change = change - (dollars * 100)

    #Determine how many quarters are needed
    quarters = change // 25
    change = change - (quarters * 25)

    #Determine how many dimes are needed
    dimes = change // 10
    change = change - (dimes * 10)

    #Determine how many nickels are needed
    nickels = change // 5
    change = change - (nickels * 5)

    #Determine how many pennies are needed
    pennies = change

    #Display coins needed
    if dollars > 0:
        if dollars == 1:
            print(f"{dollars} dollar")
        else:
            print(f"{dollars} dollars")

    if quarters > 0:
        if quarters == 1:
            print(f"{quarters} quarter")
        else:
            print(f"{quarters} quarters")

    if dimes > 0:
        if dimes == 1:
            print(f"{dimes} dime")
        else:
            print(f"{dimes} dimes")

    if nickels > 0:
        if nickels == 1:
            print(f"{nickels} nickel")
        else:
            print(f"{nickels} nickels")

    if pennies > 0:
        if pennies == 1:
            print(f"{pennies} penny")
        else:
            print(f"{pennies} pennies")

def main():
    #Logic goes here

    #Generate the amound owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)
    print(f"Amount owed: ${amount_owed:.2f}")

    #Create variable to represent money put into machine
    money_in = float(input("How much money are you putting into the machine? $"))

    #Calculate the change owed
    change = money_in - amount_owed
    print(f"Change owed: ${change:.2f}")

    #Call the function to disperse the change
    disperse_change(change) 

#call the main function
main()