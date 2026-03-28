#task-4 calculator program
a=int(input("enter a number"))
b=int(input("enter a number"))
operator=input("enter an operator (+,-,*,//,/,%) :")
match operator:
    case "+":
        print("sum of two numbers is",a+b)
    case "-":
        print("subtraction of two numbers is",a-b)
    case "*":
        print("multiplication of two numbers is",a*b)
    case "/":
        if b !=0:
            print("float division of two numbers is",a/b)
        else:
            print("Error: cannot divide by zero")
    case "//":
        if b !=0:
            print("interger division of two numbers is",a//b)
        else:
             print("Error: cannot divide by zero")
    case "%":
        if b != 0:
            print("division(result is remmainder) of two numbers is",a%b)
        else:
             print("Error: cannot divide by zero")
    case _:
        print("enter correct operator")
        
