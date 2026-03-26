print("=============simple Calculator==========")
num1 = float(input("Enter the first number: "))
op = input("Chose operator (+ - * /): ")
num2 = float(input("Enter the second number: "))
if op == "+":
   result = num1 + num2
elif op == "-":
   result = num1 - num2
elif op == "*":
   result = num1 * num2
elif op == "/":
   result = num1 / num2
else:
   result = "Invalid operator"

print("Result =",result)
   
   
