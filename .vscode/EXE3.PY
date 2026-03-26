bill = float(input("Enter your total bill amount ($): "))
tip_percent = float(input("Enter tip percentage (%): "))

tip_amount = bill * tip_percent /100
grandtoltal = bill + tip_percent 

print("Tip amount:", round(tip_amount, 2 ))
print("Grade toltal",round(grandtoltal))