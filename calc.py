a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

Operation = input("Enter operation(+,-,*,/):")

if Operation == "+" or Operation == "add":
    print("Result:", a + b)

elif Operation == "-" or Operation == "subtract":
    print("Result:", a - b)

elif Operation == "*" or Operation == "multiply":
    print("Result:", a * b)

elif Operation == "/" or Operation == "divide":
    if b == 0:
         print("Result:", a / b)

else:
    print("Invalid operation")
     

