# Inputs we need from user
# Total rent
# Total food ordered from snacking
# Electricity units spend
# Charge per unit
# Persons living in hostel/flat



rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter your amount of food ordered = "))
electricity_spend = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
persons = int(input("Enter the number of persons living in room/flar = "))

total_bill = electricity_spend * charge_per_unit

output = (food + rent + total_bill) // persons

print("Each person will pay = ", output)