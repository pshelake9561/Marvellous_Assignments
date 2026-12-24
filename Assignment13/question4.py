#4. Write a program which accepts one number and print binary equivalent.
def get_binary(No):
    if No == 0:
        return 0

    
    b = ""
    while No > 0:
        q = No // 2
        r = No % 2
        No = q
        b = str(r) + b
    return b


def main():
    No = int(input("Enter a number: "))
    Ans = get_binary(No)
    print("Equivalent binary is: ", Ans)


if __name__ == "__main__":
    main()