



def add(a, b):

    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"
    
while True:

    print("1 → Add\n2 → Subtract\n3 → Multiply\n4 → Divide\n5 → Show history\n6 → Exit")
    user = int(input("choose: "))

    if user == 6:
        print("Goodbye 👋")
        break
    
    elif user ==5:
        print("-----HISTORY-----")
        with open("save.txt", "r") as file:
            print(file.read())
        continue

    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))

    if user == 1:
        print("Answer: ",  add(a , b))
        file = open("save.txt", "a")
        file.write(f"{a} + {b} = {add(a, b)}\n")
        file.close()


    elif user == 2:
        print("Answer: ",  sub(a , b))
        file = open("save.txt", "a")
        file.write(f"{a} - {b} = {sub(a, b)}\n")
        file.close()


    elif user == 3: 
        print("Answer: ",  mul(a , b))
        file = open("save.txt", "a")
        file.write(f"{a} * {b} = {mul(a, b)}\n")
        file.close()


    elif user == 4:
        print("Answer: ",  div(a , b))
        file = open("save.txt", "a")
        file.write(f"{a} / {b} = {div(a, b)}\n")
        file.close()

    
    else:
        print("Invalid choice: ")
        


    
