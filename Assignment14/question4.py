#4. Write a lambda function which accpets two numbers and returns maximum number.
minimum  = lambda No1, No2 : No1 < No2

def main():
    No1 = int(input("Enter First number: "))
    No2 = int(input("Enter Second number: "))
    Ans  = minimum(No1,No2)
    if Ans == True:
        print("First number is less than second number")
    else:
        print("Second number is less then First number")

if __name__ == "__main__":
    main()