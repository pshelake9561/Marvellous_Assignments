#3. Write a program which accepts one number and prints factorial of that number.
def facto(No):
    Res = 1
    for i in range(1,No+1):
        Res = Res * i
    return Res

def main():
    No = int(input("Enter a number: "))
    Ans = facto(No)
    print("Factorial of number is: ", Ans)

if __name__ == "__main__":
    main()