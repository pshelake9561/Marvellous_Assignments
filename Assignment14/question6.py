#6. Write a lambda function which accepts one number and return True if number is odd otherwise False. 

is_odd = lambda No : No % 2 != 0

def main():
    No = int(input("Enter a number: "))
    Ans = is_odd(No)
    print("Is Odd: ", Ans)


if __name__ == "__main__":
    main()
    