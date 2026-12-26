#9. Write a lambda function which accepts two numbers and returns multiplication.

multiplication = lambda No1, No2 : No1 * No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = multiplication(No1, No2)
    print("Multiplication of two number is: ", Ans)
    
    
if __name__ == "__main__":
    main()
        