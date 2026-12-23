#2. Write a program which accepts one number and prints sum of first N natual numbers.

def Sum(No):
    Res = 0
    for i in range(1, No+1):
        Res = Res + i
    return Res

def main():
    No = int(input("Enter a number: "))
    Ans = Sum(No)
    print(Ans)


if __name__ == "__main__":
    main()