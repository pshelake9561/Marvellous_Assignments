#8. Write a lambda function which accepts two number and return addition.

Addition = lambda No1, No2 : No1 + No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = Addition(No1, No2)
    print("Addition of two number is: ", Ans)


if __name__ == "__main__":
    main()
    