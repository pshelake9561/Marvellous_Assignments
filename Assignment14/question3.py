#3. Write a lambda function which accpets two numbers and returns maximum number.

maximum = lambda No1, No2 : No1 > No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = maximum(No1, No2)
    if Ans == True:
        print("First number is greater than Second number")
    else:
        print("Second number is greater then First number")

if __name__ == "__main__":
    main()