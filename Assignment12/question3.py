#3. Write a program which accept two numbers and prints addition, subtraction, multiplication and division.
def addition(No1,No2):
    return No1 + No2

def subtraction(No1,No2):
    return No1 - No2

def multiplication(No1,No2):
    return No1 * No2

def division(No1,No2):
    return No1 / No2


def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = addition(No1, No2)
    print("Addition of both numbers is: ", Ans)

    Ans = subtraction(No1, No2)
    print("Subtraction of both numbers is: ", Ans)

    Ans = multiplication(No1, No2)
    print("Multiplication of both numbers is: ", Ans)
    
    Ans = division(No1, No2)
    print("Division of both numbers is: ", Ans)

if __name__ == "__main__":
    main()