try:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    print("What kind of operation do you want to perform.\nPress + for addition.\nPress - for substraction.\nPress * for multiplication.\nPress / for division.")
    o=(input("Enter the operation you want to perform: "))
    match o:
        case "+" :
             print(f"The result is {a + b}")
        case "-" :
            print(f"The result is {a - b}")
        case "*" :
             print(f"The result is {a * b}")
        case "/" :
             print(f"The result is {a / b}")
        case default:
            print(f"There was an error.")                    
except Exception as e:
    print("Invalid value of a and b")

