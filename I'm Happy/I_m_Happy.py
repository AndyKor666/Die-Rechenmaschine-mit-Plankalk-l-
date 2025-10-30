def Plus(a, b):
    return a + b
def Minus(a, b):
    return a - b
def Mult(a, b):
    return a * b
def Termin(a, b):
    if b == 0:
        print(">> ERR . . . Division by zero is not allowed.")
        print("--------------------------------")
        return None
    else:
        return a / b
def Perc(a, b):
    return (a * b) / 100

while True:
    print("\n======= HAPPY CALCULATOR =======") 
    print("--------------------------------") 
    print(">> Press 1 to '+' numbers . . .") 
    print(">> Press 2 to '-' numbers . . .") 
    print(">> Press 3 to '*' numbers . . .") 
    print(">> Press 4 to '/' numbers . . .") 
    print(">> Press 5 to '%' numbers . . .")
    print(">> Press 0 to EXIT . . .")
    print("--------------------------------")
    choice=input(">> Your choice -> ").strip()
    print("--------------------------------")
    if not choice.isdigit() or int(choice) not in range(0,6):
        print(">> ERR . . . Invalid choice.")
        print("--------------------------------")
        continue
    choice=int(choice)
    if choice==0:
        print(">> Bye-bye . . .")
        print("--------------------------------")
        print("================================")
        break
    try:
        n1=float(input(">> Input the 1st number: ").replace(",", "."))
        n2=float(input(">> Input the 2nd number: ").replace(",", "."))
    except ValueError:
        print("--------------------------------")
        print(">> ERR . . . Please, enter VALID numbers.")
        print("--------------------------------")
        continue
    print("--------------------------------")
    if choice == 1:
        print(f">> Result: {Plus(n1, n2)}")
    elif choice == 2:
        print(f">> Result: {Minus(n1, n2)}")
    elif choice == 3:
        print(f">> Result: {Mult(n1, n2)}")
    elif choice == 4:
        result = Termin(n1, n2)
        if result is not None:
            print(f">> Result: {result}")
    elif choice == 5:
        print(f">> Result: {Perc(n1, n2)}")
    print("--------------------------------")
    yn=input(">> Shall we continue? (y/n) -> ").strip().lower()
    print("--------------------------------")
    if yn=="n":
        print(">> Bye-bye . . .")
        print("--------------------------------")
        print("================================")
        break
    elif yn!="y":
        print(">> ERR . . . Invalid input. Returning to menu . . .")
        print("--------------------------------")