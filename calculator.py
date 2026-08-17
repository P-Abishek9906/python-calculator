def add(a,f):
    return a+f
def subtract(a,f):
    return a-f
def multiply(a,f):
    return a*f
def divide(a,f):
    if f==0:
        return "Can't divide by zero"
    return a/f
while True:
    print("/Calculator")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Goodbye")
    choice=input("Enter your choice: ")
    if choice=="5":
        print("hey consider 1,2,3,4, you idiot")
        break
    if choice not in["1","2","3","4"]:
        print("Invalid choice!")
        continue
    try:
        num1=float(input("Enter a first number: "))
        num2=float(input("Enter a second number: "))

        if choice=="1":
           result=add(num1,num2)

        elif choice=="2":
           result=subtract(num1,num2)

        elif choice=="3":
           result=multiply(num1,num2)

        elif choice=="4":
           result=divide(num1,num2)
        print("Result:", result)
    except  ValueError:
        print("Enter valid number.")               