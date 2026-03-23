#input we need from the user
#total rent
#total food ordered 
#electricity units spend
#charge per unit

#output
#total amount you have to pay is

rent = int(input("enter your flat rent = ") or 0)
food = int(input("enter the amount of food ordered = "))
electricity = int(input("enter the total of electricity spend = "))
charge_per_unit = int(input("enter the charge per unit = "))
persons = int(input("enter the number of person living in flat = "))

 
total_bill = electricity * charge_per_unit

output = (food + rent + total_bill)//persons

print("each person will pay = ",output )
