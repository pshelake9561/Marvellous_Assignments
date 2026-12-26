#1. Write a lambda function which accpets one number and returns square of that number.
square = lambda No : No * No

def main():
    No = int(input("Enter a number: "))
    Ans = square(No)
    print("Square of number is: ", Ans)

if __name__ == "__main__":
    main()