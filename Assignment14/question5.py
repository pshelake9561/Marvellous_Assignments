#5. Write a lambda function which accepts one number and return True if number is even otherwise False. 

is_even = lambda No : No % 2 == 0

def main():
    No = int(input("Enter a number: "))
    Ans = is_even(No)
    print("Is Even: ", Ans)


if __name__ == "__main__":
    main()
    