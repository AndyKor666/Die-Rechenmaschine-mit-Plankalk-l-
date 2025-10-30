# -> main menu looks
print("\n======= HAPPY CALCULATOR =======") 
print("--------------------------------") 
print(">> Press 1 to '+' numbers . . .") 
print(">> Press 2 to '-' numbers . . .") 
print(">> Press 3 to '*' numbers . . .") 
print(">> Press 4 to '/' numbers . . .") 
print(">> Press 5 to '%' numbers . . .")
print(">> Press 0 to EXIT . . .")
print("--------------------------------")

# -> inputs
n1=float(input(">> Input the 1st number: ").replace(",", "."))
n2=float(input(">> Input the 2nd number: ").replace(",", "."))
choice=input(">> Your choice -> ").strip()
yn=input(">> Shall we continue? (y/n) -> ").strip().lower()
   
# -> printing results
print(f">> Result: {Plus(n1, n2)}")
print(f">> Result: {Minus(n1, n2)}")
print(f">> Result: {Mult(n1, n2)}")
print(f">> Result: {result}")
print(f">> Result: {Perc(n1, n2)}")

# -> printing errors
print(">> ERR . . . Division by zero is not allowed.")
print(">> ERR . . . Invalid choice.")
print(">> ERR . . . Invalid input. Returning to menu . . .")
print(">> ERR . . . Division by zero is not allowed.")
print(">> ERR . . . Please, enter VALID numbers.")