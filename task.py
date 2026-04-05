# num = int(input("enter a number"))
# if num> 0:
#     print("It is positive")
# elif num<0:
#     print("It is Negative")
# else:
#     print("Zero")
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
op = input("enter operator(+, -, *, /):")
if op == "+":
    print(a+b)
elif op =="-":
    print(a-b)
elif op =="*":
    print(a*b)
elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid")



