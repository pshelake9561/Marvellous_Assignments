#2. Write a lambda function which accpets one number and returns cube of that number.
cube = lambda No : No * No * No

def main():
    No = int(input("Enter a number: "))
    Ans = cube(No)
    print("Cube of number is: ",Ans)

if __name__ == "__main__":
    main()