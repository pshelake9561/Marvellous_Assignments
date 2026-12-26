#7. Write a lambda function which accepts one number and return True if divisible by 5.

is_divisible_by_5 = lambda No: No % 5 == 0

def main():
    No = int(input("Enater a number: "))
    Ans = is_divisible_by_5(No)
    print("Is number divisible by 5: ", Ans)

if __name__ == "__main__":
    main()