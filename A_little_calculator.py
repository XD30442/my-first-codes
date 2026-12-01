#This, is a little calcultor

Number1 = int(input("Write the first number: "))
Operation = input("Write the operation you want to do: ")
Number2 = int(input("Write the second number: "))

if Operation == int:
    print("You have to write a operation")
elif Operation == "+":
    Result = Number1 + Number2
    print(f"The result of the operation is: {Result}")
elif Operation == "-":
    Result = Number1 - Number2
    print(f"The result of the operation is {Result}")
elif Operation == "*":
    Result = Number1 * Number2
    print(f"The result of the operation is {Result}")
elif Operation == "/":
    Result = Number1 / Number2
    print(f"The result of the operation is {Result}")
