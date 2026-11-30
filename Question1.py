#10000,4yrs,2% input(),int()
def calculateInterest():
    interest = int(input("Enter rate :"))/100
    time = int(input("Enter time(number of years):"))
    amount = int(input("Enter Amount:")) 

    balance = amount * ((1 + interest)**time)
    # 1000 * (1+0.02)**4yrs
    #balance = 1000 * ((1.02)**4)= 1.08243216 

    print(balance)

calculateInterest()
